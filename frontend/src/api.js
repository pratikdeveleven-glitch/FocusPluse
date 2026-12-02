const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
let token = localStorage.getItem('fp_token') || ''
export const setToken = value => { token=value||''; if(token)localStorage.setItem('fp_token',token);else localStorage.removeItem('fp_token') }
export const getToken = () => token
async function request(path, options={}) {
  const headers={'Content-Type':'application/json',...(token?{Authorization:`Bearer ${token}`}:{}) ,...(options.headers||{})}
  const res=await fetch(`${API}${path}`,{...options,headers})
  if(!res.ok){let msg=`Request failed (${res.status})`;try{msg=(await res.json()).detail||msg}catch{};throw new Error(msg)}
  return res.json()
}
export const api={
 requestOtp:d=>request('/api/auth/request-otp',{method:'POST',body:JSON.stringify(d)}),
 verifyOtp:d=>request('/api/auth/verify-otp',{method:'POST',body:JSON.stringify(d)}),
 me:()=>request('/api/me'),state:()=>request('/api/state'),
 addRoutine:d=>request('/api/routines',{method:'POST',body:JSON.stringify(d)}),
 updateRoutine:(id,d)=>request(`/api/routines/${id}`,{method:'PATCH',body:JSON.stringify(d)}),deleteRoutine:id=>request(`/api/routines/${id}`,{method:'DELETE'}),
 addSession:d=>request('/api/study-sessions',{method:'POST',body:JSON.stringify(d)}),resetDay:d=>request('/api/day/reset',{method:'POST',body:JSON.stringify(d)}),
 setGoal:m=>request('/api/settings/daily-goal',{method:'PUT',body:JSON.stringify({minutes:m})}),aiRoutine:d=>request('/api/ai/routine',{method:'POST',body:JSON.stringify(d)}),
 contact:d=>request('/api/contact',{method:'POST',body:JSON.stringify(d)}),rewards:()=>request('/api/rewards'),leaderboard:()=>request('/api/leaderboard/monthly'),time:()=>request('/api/time')
}
