import "./globals.css";
import type { Metadata } from "next";
export const metadata: Metadata = { title:"TrueFit — fit, made personal", description:"A thoughtful clothing-fit companion." };
export default function RootLayout({children}:{children:React.ReactNode}) {
 return <html lang="en"><body>{children}</body></html>;
}
