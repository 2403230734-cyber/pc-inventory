import {api} from './api.js';
const resource='productos-catalogo/';
export function listar(filters={}){const params=new URLSearchParams();for(const [k,v] of Object.entries(filters)){if(String(v).trim()!=='')params.set(k,v);}return api(resource+(params.size?'?'+params.toString():''));}
export const catalogos=()=>Promise.all([api('proveedores/'),api('categorias/')]);
export const guardar=(data,id)=>api(resource+(id?`${id}/`:''),{method:id?'PUT':'POST',data});
export const eliminar=id=>api(`${resource}${id}/`,{method:'DELETE'});
