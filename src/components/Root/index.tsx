import React from 'react';
import Chatbot from '@site/src/components/Chatbot';

// This component wraps the entire app and provides the chatbot on all pages
export default function Root({children}: {children: React.ReactNode}) {
  // Get API URL from environment or use default
  const apiUrl = 
    typeof window !== 'undefined' 
      ? (window as any).CHATBOT_API_URL || 'http://localhost:8000'
      : 'http://localhost:8000';

  return (
    <>
      {children}
      <Chatbot apiUrl={apiUrl} />
    </>
  );
}

