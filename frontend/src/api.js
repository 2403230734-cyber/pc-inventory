const BASE = 'http://127.0.0.1:8000/api/';
export function clearSession(){sessionStorage.removeItem('access');sessionStorage.removeItem('refresh');}
export async function api(path, {method='GET',data,auth=true}={}) {
  const headers={'Accept':'application/json'};
  if(data!==undefined) headers['Content-Type']='application/json';
  if(auth) headers.Authorization=`Bearer ${sessionStorage.getItem('access') || ''}`;
  let response;
  try { response=await fetch(BASE+path,{method,headers,body:data===undefined?undefined:JSON.stringify(data)}); }
  catch { throw new Error('No se pudo conectar con el servidor. Revisa que Django esté funcionando.'); }
  if(response.status===401 && auth){clearSession();window.dispatchEvent(new Event('session-expired'));throw new Error('Sesión expirada. Inicia sesión nuevamente.');}
  const result=response.status===204?null:await response.json().catch(()=>null);
  if(!response.ok) throw new Error(result?.detail || (result && typeof result==='object'?Object.entries(result).map(([k,v])=>`${k}: ${Array.isArray(v)?v.join(', '):v}`).join(' · '):`Error HTTP ${response.status}`));
  return result;
}
