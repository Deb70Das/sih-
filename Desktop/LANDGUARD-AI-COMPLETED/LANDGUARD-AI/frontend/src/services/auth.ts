export const isLoggedIn=()=>localStorage.getItem('landguard_user')!==null;
export function login(email:string){localStorage.setItem('landguard_user',JSON.stringify({email}));}
export function logout(){localStorage.removeItem('landguard_user');}
