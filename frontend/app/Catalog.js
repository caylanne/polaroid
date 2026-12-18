"use client";
import { useState } from "react";

const brl = (v) => Number(v).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });

export default function Catalog({ products, categories, whatsapp }) {
  const [cat, setCat] = useState(null);
  const wa = (text) => `https://wa.me/${whatsapp}?text=${encodeURIComponent(text)}`;
  const list = cat ? products.filter((p) => p.category === cat) : products;

  return (
    <>
      {categories.length > 0 && (
        <nav className="tabs">
          <button className={!cat ? "tab on" : "tab"} onClick={() => setCat(null)}>Todos</button>
          {categories.map((c) => (
            <button key={c.id} className={cat === c.id ? "tab on" : "tab"} onClick={() => setCat(c.id)}>
              {c.name}
            </button>
          ))}
        </nav>
      )}
      <main className="grid">
        {list.length === 0 && <p className="empty">Nenhum produto disponível no momento.</p>}
        {list.map((p) => (
          <article className="card" key={p.id}>
            {p.image ? <img src={p.image} alt={p.name} /> : <div className="noimg">📷</div>}
            <div className="body">
              <h2>{p.name}</h2>
              <p className="price">{brl(p.price)}</p>
              <ul>{p.items.map((i, k) => <li key={k}>{i}</li>)}</ul>
              <a className="btn primary full" target="_blank" rel="noopener"
                 href={wa(`Olá! Quero o *${p.name}* (${brl(p.price)}) 💙`)}>
                Quero esse
              </a>
            </div>
          </article>
        ))}
      </main>
    </>
  );
}
