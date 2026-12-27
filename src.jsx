import React, {useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';

function App() {
  const [health, setHealth] = useState('verificando');
  const [devices, setDevices] = useState([]);
  const [name, setName] = useState('');
  const [platform, setPlatform] = useState('android');
  const [owner, setOwner] = useState('');
  const [authorized, setAuthorized] = useState(false);
  const [error, setError] = useState('');

  async function refresh() {
    try {
      const h = await fetch('http://localhost:8000/health').then(r => r.json());
      setHealth(h.status);
      setDevices(await fetch('http://localhost:8000/api/devices').then(r => r.json()));
    } catch { setHealth('indisponível'); }
  }
  useEffect(() => { refresh(); }, []);

  async function addDevice(e) {
    e.preventDefault(); setError('');
    try {
      const r = await fetch('http://localhost:8000/api/devices', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({name, platform, owner_label:owner, authorization_confirmed:authorized, notes:''})
      });
      const data = await r.json();
      if (!r.ok) throw new Error(data.detail || 'Falha ao cadastrar');
      setName(''); setOwner(''); setAuthorized(false); refresh();
    } catch(err) { setError(err.message); }
  }

  return <main>
    <header><div><small>PLATAFORMA DE OPERAÇÕES DIGITAIS</small><h1>CTOS <span>ONE</span></h1></div><div className="status">API: {health}</div></header>
    <section className="hero"><div><p className="eyebrow">CENTRAL DE CONTROLE</p><h2>Visibilidade. Segurança. Evidências.</h2><p>Gerencie ativos autorizados e acompanhe operações auditáveis em um único lugar.</p></div></section>
    <section className="stats"><article><small>ATIVOS CADASTRADOS</small><strong>{devices.length}</strong></article><article><small>ESTADO DA API</small><strong>{health === 'ok' ? 'ONLINE' : 'OFFLINE'}</strong></article><article><small>VERSÃO</small><strong>0.1.0</strong></article></section>
    <section className="panel"><h2>Inventário de dispositivos</h2><form onSubmit={addDevice}>
      <input placeholder="Nome do dispositivo" value={name} onChange={e=>setName(e.target.value)} required/>
      <select value={platform} onChange={e=>setPlatform(e.target.value)}><option value="android">Android</option><option value="ios">iOS</option><option value="windows">Windows</option><option value="linux">Linux</option><option value="macos">macOS</option><option value="other">Outro</option></select>
      <input placeholder="Responsável / proprietário" value={owner} onChange={e=>setOwner(e.target.value)} required/>
      <label><input type="checkbox" checked={authorized} onChange={e=>setAuthorized(e.target.checked)}/> Confirmo que tenho autorização para cadastrar este dispositivo.</label>
      <button>Adicionar ativo</button>{error && <p className="error">{error}</p>}
    </form>
    <div className="list">{devices.map(d=><div className="device" key={d.id}><b>{d.name}</b><span>{d.platform} · {d.owner_label}</span><small>{d.authorization_confirmed ? 'Autorização registrada' : 'Pendente'}</small></div>)}{devices.length===0 && <p className="muted">Nenhum dispositivo cadastrado.</p>}</div></section>
    <footer>CTOS ONE · Ambiente inicial de desenvolvimento · Operações autorizadas</footer>
  </main>;
}
createRoot(document.getElementById('root')).render(<App/>);
