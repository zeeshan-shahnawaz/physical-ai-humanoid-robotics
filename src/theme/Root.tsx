import React from 'react';

// This is the root component that wraps all pages
// It's used by Docusaurus to inject global components
export default function Root({children}: {children: React.ReactNode}) {
  return <>{children}</>;
}

