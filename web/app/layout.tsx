import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "StockForecast",
  description: "Stock price forecasting dashboard scaffold",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
