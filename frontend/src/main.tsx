import React from 'react';
import ReactDOM from 'react-dom/client';
import '@fontsource-variable/geist/wght.css';
import '@fontsource-variable/geist-mono/wght.css';
import '@fontsource/libre-baskerville/400.css';
import '@fontsource/libre-baskerville/700.css';
import { App } from './App';
import './styles.css';
import './landing.css';

document.documentElement.classList.add('m-enter');
window.setTimeout(() => document.documentElement.classList.add('m-enter-done'), 700);

const rootElement = document.getElementById('root');
if (!rootElement) throw new Error('No se encontró el contenedor #root');
ReactDOM.createRoot(rootElement).render(
  <React.StrictMode><App /></React.StrictMode>,
);
