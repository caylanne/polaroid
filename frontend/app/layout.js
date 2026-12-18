import "./globals.css";

export const metadata = {
  title: "Memórias Polaroid — Catálogo",
  description: "Boxes e presentes personalizados com fotos polaroid. Escolha o seu e peça pelo WhatsApp!",
};

export default function RootLayout({ children }) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  );
}
