from datetime import date, datetime, timedelta
from collections import defaultdict
from datetime import timezone
import os, hmac, hashlib, secrets, jwt
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, EmailStr
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from .database import Base, engine, get_db
from .models import User, OTPCode, RoutineItem, StudySession, DailyState, Setting, ContactMessage

Base.metadata.create_all(bind=engine)
app=FastAPI(title='FocusPulse API',version='3.0.0',description='Personal study companion with OTP sandbox authentication')
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://focus-pluse-lzff.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Fixed IST offset avoids missing Windows IANA timezone databases.
TZ=timezone(timedelta(hours=5, minutes=30), name='IST')
SECRET=os.getenv('FOCUSPULSE_SECRET','DEV_ONLY_CHANGE_THIS_SECRET_BEFORE_DEPLOYMENT')
OTP_MODE=os.getenv('OTP_MODE','sandbox').lower()
def now_ist(): return datetime.now(TZ)
def today_key(): return now_ist().date().isoformat()
def hash_text(v): return hmac.new(SECRET.encode(),v.encode(),hashlib.sha256).hexdigest()
def token_for(user):
    return jwt.encode({'sub':str(user.id),'exp':datetime.utcnow()+timedelta(days=7),'iss':'focuspulse','aud':'focuspulse-web'},SECRET,algorithm='HS256')
def current_user(authorization: str|None=Header(default=None),db:Session=Depends(get_db)):
    if not authorization or not authorization.startswith('Bearer '): raise HTTPException(401,'Please sign in')
    try:
        claims=jwt.decode(authorization[7:],SECRET,algorithms=['HS256'],issuer='focuspulse',audience='focuspulse-web',options={'require':['exp','iss','aud','sub']})
        user=db.get(User,int(claims['sub']))
        if not user: raise ValueError()
        return user
    except Exception: raise HTTPException(401,'Session expired. Please sign in again.')
def user_setting(db,u,key,default):
    row=db.scalar(select(Setting).where(Setting.user_id==u.id,Setting.key==key))
    return row.value if row else default

class OTPRequest(BaseModel): identifier: str=Field(min_length=5,max_length=255); name: str=Field(default='',max_length=120); mode: str='login'
class OTPVerify(BaseModel): identifier: str=Field(min_length=5,max_length=255); code: str=Field(min_length=6,max_length=6); name: str=''; referral_code: str=''; mode: str='login'
class RoutineCreate(BaseModel): title:str=Field(min_length=1,max_length=180); category:str='Deep Work'; scheduled_time:str='09:00'; priority:str='MED'; block:str='Deep Work & Academics'; description:str=''
class RoutineUpdate(BaseModel): title:str|None=None; category:str|None=None; scheduled_time:str|None=None; priority:str|None=None; block:str|None=None; description:str|None=None; completed:bool|None=None
class SessionCreate(BaseModel): topic:str; duration_minutes:int=Field(ge=1,le=1440); flow_rating:int=Field(default=3,ge=1,le=5); notes:str=''
class ResetCreate(BaseModel): reflection:str=''; energy_state:str='Steady'
class AIRoutineRequest(BaseModel): focus:str='Study'; start_time:str='07:00'; end_time:str='22:00'; break_minutes:int=Field(default=15,ge=5,le=60); goal_minutes:int=Field(default=180,ge=30,le=720)
class ContactRequest(BaseModel): message:str=Field(min_length=10,max_length=3000)
class ReferralRequest(BaseModel): code:str

@app.get('/')
def root(): return {'name':'FocusPulse API','version':'3.0.0','docs':'/docs'}
@app.get('/api/health')
def health(): return {'status':'ok','database':engine.dialect.name}
@app.post('/api/auth/request-otp')
def request_otp(p:OTPRequest,db:Session=Depends(get_db)):
    if OTP_MODE!='sandbox': raise HTTPException(501,'Configure an email/SMS OTP provider before disabling sandbox mode')
    identifier=p.identifier.strip().lower()
    if not (('@' in identifier and '.' in identifier.split('@')[-1]) or (identifier.replace('+','').replace(' ','').replace('-','').isdigit() and len(identifier.replace('+','').replace(' ','').replace('-',''))>=10)):
        raise HTTPException(400,'Enter a valid email address or mobile number with country code')
    existing=db.scalar(select(User).where(User.email==identifier))
    if p.mode=='signup' and existing: raise HTTPException(409,'An account already exists. Please use Login.')
    if p.mode=='login' and not existing: raise HTTPException(404,'No account found. Please create an account first.')
    code=f'{secrets.randbelow(1000000):06d}'
    db.query(OTPCode).filter(OTPCode.email==identifier,OTPCode.used==False).delete()
    row=OTPCode(email=identifier,code_hash=hash_text(code),name=p.name.strip(),expires_at=datetime.utcnow()+timedelta(minutes=5))
    db.add(row);db.commit()
    return {'success':True,'message':'Sandbox OTP generated. It expires in 5 minutes.','delivery':'sandbox','sandbox_otp':code,'destination':identifier}
@app.post('/api/auth/verify-otp')
def verify_otp(p:OTPVerify,db:Session=Depends(get_db)):
    identifier=p.identifier.strip().lower(); row=db.scalar(select(OTPCode).where(OTPCode.email==identifier,OTPCode.used==False).order_by(OTPCode.id.desc()))
    if not row or row.expires_at<datetime.utcnow() or not hmac.compare_digest(row.code_hash,hash_text(p.code)): raise HTTPException(400,'Invalid or expired OTP')
    user=db.scalar(select(User).where(User.email==identifier)); created=False
    if p.mode=='signup':
        if user: raise HTTPException(409,'Account already exists. Please log in.')
        if not p.name.strip(): raise HTTPException(400,'Full name is required to create an account')
        referrer=None
        if p.referral_code.strip():
            referrer=db.scalar(select(User).where(User.referral_code==p.referral_code.strip().upper()))
            if not referrer: raise HTTPException(400,'Referral code not found')
        user=User(email=identifier,name=p.name.strip()[:120],referral_code=secrets.token_hex(4).upper(),referred_by_id=referrer.id if referrer else None)
        db.add(user);db.flush();created=True
        if referrer: referrer.referral_points+=100
        db.add(Setting(user_id=user.id,key='daily_goal',value='180'))
    elif not user:
        raise HTTPException(404,'No account found. Please create an account first.')
    row.used=True
    db.commit();db.refresh(user)
    return {'access_token':token_for(user),'token_type':'bearer','created':created,'user':{'id':user.id,'name':user.name,'email':user.email,'referral_code':user.referral_code,'referral_points':user.referral_points}}
@app.get('/api/me')
def me(u:User=Depends(current_user)):
    return {'id':u.id,'name':u.name,'email':u.email,'referral_code':u.referral_code,'referral_points':u.referral_points}

@app.get('/api/time')
def india_time():
    n=now_ist();return {'timezone':'Asia/Kolkata','time':n.isoformat(),'formatted':n.strftime('%I:%M:%S %p'),'date':n.strftime('%A, %d %B %Y')}
@app.get('/api/state')
def get_state(db:Session=Depends(get_db),u:User=Depends(current_user)):
    key=today_key(); items=db.scalars(select(RoutineItem).where(RoutineItem.user_id==u.id,RoutineItem.day_key==key).order_by(RoutineItem.scheduled_time)).all(); sessions=db.scalars(select(StudySession).where(StudySession.user_id==u.id,StudySession.day_key==key).order_by(StudySession.started_at.desc())).all()
    total=sum(s.duration_minutes for s in sessions);goal=int(user_setting(db,u,'daily_goal','180')); completed=sum(i.completed for i in items); state=db.scalar(select(DailyState).where(DailyState.user_id==u.id,DailyState.day_key==key));week=[]
    for off in range(6,-1,-1):
        d=(now_ist().date()-timedelta(days=off)).isoformat(); mins=db.scalar(select(func.coalesce(func.sum(StudySession.duration_minutes),0)).where(StudySession.user_id==u.id,StudySession.day_key==d));week.append({'day':date.fromisoformat(d).strftime('%a'),'minutes':mins})
    days=set(db.scalars(select(StudySession.day_key).where(StudySession.user_id==u.id,StudySession.duration_minutes>=1)).all());streak=0;cur=now_ist().date()
    while cur.isoformat() in days: streak+=1;cur-=timedelta(days=1)
    if not streak and (now_ist().date()-timedelta(days=1)).isoformat() in days:
        cur=now_ist().date()-timedelta(days=1)
        while cur.isoformat() in days:streak+=1;cur-=timedelta(days=1)
    return {'date':key,'routine_items':[{'id':i.id,'title':i.title,'category':i.category,'scheduled_time':i.scheduled_time,'priority':i.priority,'block':i.block,'description':i.description,'completed':i.completed} for i in items],'sessions':[{'id':s.id,'topic':s.topic,'duration_minutes':s.duration_minutes,'flow_rating':s.flow_rating,'notes':s.notes,'started_at':s.started_at.isoformat()} for s in sessions],'today_minutes':total,'daily_goal':goal,'completed_items':completed,'total_items':len(items),'streak':streak,'weekly_minutes':week,'reflection':state.reflection if state else '', 'energy_state':state.energy_state if state else 'Steady','reset_done':state.reset_done if state else False}
@app.post('/api/routines')
def create_routine(p:RoutineCreate,db:Session=Depends(get_db),u:User=Depends(current_user)):
    i=RoutineItem(user_id=u.id,day_key=today_key(),**p.model_dump());db.add(i);db.commit();db.refresh(i);return {'id':i.id,**p.model_dump(),'completed':False}
def owned_item(item_id,db,u):
    i=db.scalar(select(RoutineItem).where(RoutineItem.id==item_id,RoutineItem.user_id==u.id))
    if not i:
        raise HTTPException(404,'Routine item not found')
    return i
@app.patch('/api/routines/{item_id}')
def update_routine(item_id:int,p:RoutineUpdate,db:Session=Depends(get_db),u:User=Depends(current_user)):
    i=owned_item(item_id,db,u)
    for k,v in p.model_dump(exclude_unset=True).items():setattr(i,k,v)
    db.commit();db.refresh(i);return {'id':i.id,'title':i.title,'category':i.category,'scheduled_time':i.scheduled_time,'priority':i.priority,'block':i.block,'description':i.description,'completed':i.completed}
@app.delete('/api/routines/{item_id}')
def delete_routine(item_id:int,db:Session=Depends(get_db),u:User=Depends(current_user)):
    i=owned_item(item_id,db,u);db.delete(i);db.commit();return {'deleted':True}
@app.post('/api/study-sessions')
def create_session(p:SessionCreate,db:Session=Depends(get_db),u:User=Depends(current_user)):
    s=StudySession(user_id=u.id,day_key=today_key(),**p.model_dump());db.add(s);db.commit();db.refresh(s);return {'id':s.id,'topic':s.topic,'duration_minutes':s.duration_minutes,'flow_rating':s.flow_rating,'notes':s.notes,'started_at':s.started_at.isoformat()}
@app.post('/api/day/reset')
def reset_day(p:ResetCreate,db:Session=Depends(get_db),u:User=Depends(current_user)):
    key=today_key();s=db.scalar(select(DailyState).where(DailyState.user_id==u.id,DailyState.day_key==key))
    if not s:s=DailyState(user_id=u.id,day_key=key);db.add(s)
    s.reflection=p.reflection;s.energy_state=p.energy_state;s.reset_done=True;db.commit();return {'success':True,'message':'Daily reflection archived'}
@app.put('/api/settings/daily-goal')
def set_goal(p:dict,db:Session=Depends(get_db),u:User=Depends(current_user)):
    v=int(p.get('minutes',180))
    if not 1<=v<=1440:raise HTTPException(400,'Goal must be between 1 and 1440 minutes')
    s=db.scalar(select(Setting).where(Setting.user_id==u.id,Setting.key=='daily_goal'))
    if not s:db.add(Setting(user_id=u.id,key='daily_goal',value=str(v)))
    else:s.value=str(v)
    db.commit();return {'daily_goal':v}
@app.post('/api/ai/routine')
def ai_routine(p:AIRoutineRequest,db:Session=Depends(get_db),u:User=Depends(current_user)):
    try: sh,sm=map(int,p.start_time.split(':'));eh,em=map(int,p.end_time.split(':'))
    except:raise HTTPException(400,'Use HH:MM time format')
    cur=sh*60+sm;end=eh*60+em
    if end<=cur:raise HTTPException(400,'End time must be later than start time')
    templates=[('Focused learning block','Deep Work',50),('Active recall & revision','Academics',35),('Practice problems','Deep Work',45),('Review notes & plan next steps','Academics',30)];remaining=p.goal_minutes;created=[];idx=0
    while remaining>0 and cur<end and idx<12:
        title,cat,suggest=templates[idx%len(templates)];mins=min(suggest,remaining,end-cur)
        if mins<15:break
        tm=f'{cur//60:02d}:{cur%60:02d}';i=RoutineItem(user_id=u.id,day_key=today_key(),title=f'{p.focus}: {title}',category=cat,scheduled_time=tm,priority='HIGH' if idx%2==0 else 'MED',block='Deep Work & Academics',description=f'AI planner suggestion · {mins} minute block',completed=False);db.add(i);db.flush();created.append({'id':i.id,'title':i.title,'category':i.category,'scheduled_time':i.scheduled_time,'priority':i.priority,'block':i.block,'description':i.description,'completed':False});cur+=mins+p.break_minutes;remaining-=mins;idx+=1
    db.commit();return {'created':len(created),'items':created,'planner':'transparent-rules-v1','remaining_goal_minutes':remaining}
@app.post('/api/contact')
def contact(p:ContactRequest,db:Session=Depends(get_db),u:User=Depends(current_user)):
    c=ContactMessage(user_id=u.id,message=p.message);db.add(c);db.commit();return {'success':True,'ticket_id':f'FP-{c.id:05d}'}
@app.post('/api/referrals/redeem')
def redeem(p:ReferralRequest,db:Session=Depends(get_db),u:User=Depends(current_user)):
    ref=db.scalar(select(User).where(User.referral_code==p.code.upper().strip()))
    if not ref or ref.id==u.id:raise HTTPException(400,'Invalid referral code')
    if u.referred_by_id:raise HTTPException(400,'A referral code has already been used on this account')
    u.referred_by_id=ref.id;ref.referral_points+=100;db.commit();return {'success':True,'points_awarded':100}
@app.get('/api/rewards')
def rewards(db:Session=Depends(get_db),u:User=Depends(current_user)):
    today=now_ist().date();start=today.replace(day=1).isoformat();end=(today.replace(day=28)+timedelta(days=4)).replace(day=1).isoformat()
    mins=db.scalar(select(func.coalesce(func.sum(StudySession.duration_minutes),0)).where(StudySession.user_id==u.id,StudySession.day_key>=start,StudySession.day_key<end));sessions=db.scalar(select(func.count(StudySession.id)).where(StudySession.user_id==u.id,StudySession.day_key>=start,StudySession.day_key<end));goal=int(user_setting(db,u,'daily_goal','180'))
    study_days=set(db.scalars(select(StudySession.day_key).where(StudySession.user_id==u.id)).all()); streak=0; cursor=today
    while cursor.isoformat() in study_days: streak+=1; cursor-=timedelta(days=1)
    if streak==0 and (today-timedelta(days=1)).isoformat() in study_days:
        cursor=today-timedelta(days=1)
        while cursor.isoformat() in study_days: streak+=1; cursor-=timedelta(days=1)
    return {'referral_points':u.referral_points,'referral_code':u.referral_code,'monthly_minutes':mins,'monthly_sessions':sessions,'achievements':[{'name':'First Focus','description':'Log your first study session','unlocked':sessions>=1},{'name':'Deep Work 5h','description':'Study for 5 hours this month','unlocked':mins>=300},{'name':'Goal Crusher','description':'Complete 10 study sessions this month','unlocked':sessions>=10},{'name':'Consistency Builder','description':'Build a 3-day streak','unlocked':streak>=3}]}
@app.get('/api/leaderboard/monthly')
def leaderboard(db:Session=Depends(get_db),u:User=Depends(current_user)):
    today=now_ist().date();start=today.replace(day=1).isoformat();end=(today.replace(day=28)+timedelta(days=4)).replace(day=1).isoformat();board=[]
    for person in db.scalars(select(User)).all():
        rows=db.execute(select(StudySession.day_key,func.sum(StudySession.duration_minutes).label('mins'),func.count(StudySession.id).label('sessions')).where(StudySession.user_id==person.id,StudySession.day_key>=start,StudySession.day_key<end).group_by(StudySession.day_key)).all()
        goal=int(user_setting(db,person,'daily_goal','180'));goal_days=sum(1 for r in rows if int(r.mins or 0)>=goal);minutes=sum(int(r.mins or 0) for r in rows);sessions=sum(int(r.sessions or 0) for r in rows)
        if goal_days: board.append({'name':person.name,'goal_days':goal_days,'minutes':minutes,'sessions':sessions,'you':person.id==u.id})
    board.sort(key=lambda x:(-x['goal_days'],-x['minutes'],-x['sessions']))
    return {'period':today.strftime('%B %Y'),'rankings':[{'rank':n+1,**r} for n,r in enumerate(board[:20])]}
