import type { Config } from "tailwindcss";
const config: Config = { content: ["./src/**/*.{js,ts,jsx,tsx}"], theme: { extend: { colors: { ink:"#18251f", sage:"#dce8df", leaf:"#315d48", cream:"#f7f7f1" }, boxShadow:{soft:"0 20px 60px rgba(29,50,38,.08)"} } }, plugins: [] };
export default config;
