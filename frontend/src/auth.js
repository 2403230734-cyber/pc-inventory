import {api,clearSession} from './api.js';
export async function login(username,password){const tokens=await api('token/',{method:'POST',data:{username,password},auth:false});sessionStorage.setItem('access',tokens.access);sessionStorage.setItem('refresh',tokens.refresh);}
export const register=data=>api('registro/',{method:'POST',data,auth:false});
export const perfil=()=>api('perfil/');
export async function logout(){try{await api('logout/',{method:'POST',data:{refresh:sessionStorage.getItem('refresh')}});}finally{clearSession();}}
