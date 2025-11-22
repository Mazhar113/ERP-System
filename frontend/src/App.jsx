import React, {useState} from 'react'

export default function App(){
  const [msg, setMsg] = useState('')
  const [resp, setResp] = useState('')

  async function send(){
    const r = await fetch('http://localhost:8003/parse', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({user:'demo', prompt: msg})
    }).then(res=>res.json())
    setResp(JSON.stringify(r))
  }

  return (
    <div style={{padding:20,fontFamily:'Arial, sans-serif'}}>
      <h1>Futurist ERP — Demo</h1>
      <p>Chat with the AI stub:</p>
      <input style={{width:'60%'}} value={msg} onChange={e=>setMsg(e.target.value)} placeholder="Type: list delayed shipments" />
      <button onClick={send} style={{marginLeft:10}}>Send</button>
      <pre style={{marginTop:20,background:'#f6f6f6',padding:10}}>{resp}</pre>
    </div>
  )
}
