import { useEffect } from 'react';

export function useTasteMotion() {
  useEffect(() => {
    for (const [id, src] of [
      ['taste-motion', '/taste/motion/motion.js'],
      ['taste-moments', '/taste/moments/moments.js'],
    ] as const) {
      if (document.getElementById(id)) continue;
      const script = document.createElement('script');
      script.id = id;
      script.type = 'module';
      script.src = src;
      document.body.appendChild(script);
    }
  }, []);
}
