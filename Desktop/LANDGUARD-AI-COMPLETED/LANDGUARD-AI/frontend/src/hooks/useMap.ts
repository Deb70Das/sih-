import {useState} from 'react'; export function useMap(){const [layer,setLayer]=useState('Risk'); return {layer,setLayer};}
