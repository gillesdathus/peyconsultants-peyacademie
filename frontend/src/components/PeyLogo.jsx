import React from 'react';

// PEY Logo Component - Icon only
export const PeyIcon = ({ className = "w-10 h-10" }) => (
  <img 
    src="/favicon.png" 
    alt="PEY" 
    className={className}
  />
);

// PEY Logo Component - Full logo with text
export const PeyLogo = ({ className = "h-10", variant = "dark" }) => (
  <img 
    src="/logo-pey.png" 
    alt="PEY Consultants" 
    className={className}
    style={{ 
      filter: variant === 'light' ? 'brightness(0) invert(1)' : 'none',
      objectFit: 'contain'
    }}
  />
);

// PEY Logo with custom sizing
export const PeyLogoFull = ({ height = 40 }) => (
  <img 
    src="/logo-pey.png" 
    alt="PEY Consultants" 
    style={{ height: `${height}px`, objectFit: 'contain' }}
  />
);

export default PeyIcon;
