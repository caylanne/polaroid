import Catalog from "./Catalog";

const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function get(path, fallback) {
  try {
    const res = await fetch(`${API}/api/${path}/`, { next: { revalidate: 30 } });
    if (!res.ok) throw new Error();
    return await res.json();
  } catch {
    return fallback;
  }
}


export default async function Home() {
  const config = await get("config", {
    store_name: "Memórias Polaroid", tagline: "", whatsapp: "", instagram_url: "#",
  });
  const products = await get("products", []);
  const categories = await get("categories", []);
  const wa = (text) => `https://wa.me/${config.whatsapp}?text=${encodeURIComponent(text)}`;

  return (
    <>
      <header className="hero">
        <h1>{config.store_name}</h1>
        <p>{config.tagline}</p>
        <div className="actions">
          <a className="btn primary" href={wa("Olá! Vim pelo catálogo e gostaria de mais informações 💙")} target="_blank" rel="noopener">
            Entre em contato conosco
          </a>
          <a className="btn ghost" href={config.instagram_url} target="_blank" rel="noopener">
            Instagram
          </a>
        </div>
      </header>

      <Catalog products={products} categories={categories} whatsapp={config.whatsapp} />

      <footer>
        <p>© {new Date().getFullYear()} {config.store_name}</p>
      </footer>
    </>
  );
}
