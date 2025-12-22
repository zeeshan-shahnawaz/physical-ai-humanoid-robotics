import React from 'react';
import Chatbot from '@site/src/components/Chatbot';

// Error boundary component to catch chatbot errors
class ChatbotErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { hasError: boolean }
> {
  constructor(props: { children: React.ReactNode }) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  componentDidCatch(error: Error, errorInfo: React.ErrorInfo) {
    console.error('Chatbot error:', error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      // Don't render chatbot if it crashes - page will still work
      return null;
    }
    return this.props.children;
  }
}

// This is the root component that wraps all pages
// It's used by Docusaurus to inject global components
export default function Root({children}: {children: React.ReactNode}) {
  // Get API URL - automatically detect production vs development
  const getApiUrl = () => {
    if (typeof window === 'undefined') {
      return 'http://localhost:8000'; // SSR fallback
    }
    
    // Check if we're on GitHub Pages (production)
    const isProduction = window.location.hostname.includes('github.io');
    
    if (isProduction) {
      // ⚠️ UPDATE THIS with your deployed backend URL after deploying to Railway/Render
      // Example: 'https://your-app-name.railway.app'
      // Or set it via environment variable
      return process.env.REACT_APP_API_URL || 'https://physical-ai-humanoid-robotics-production-a9b3.up.railway.app';
    }
    
    // Development - use localhost
    return 'http://localhost:8000';
  };
  
  const apiUrl = getApiUrl();

  // Only load chatbot in browser (not during SSR)
  const [isClient, setIsClient] = React.useState(false);

  React.useEffect(() => {
    setIsClient(true);
  }, []);

  return (
    <>
      {children}
      {isClient && (
        <ChatbotErrorBoundary>
          <Chatbot apiUrl={apiUrl} />
        </ChatbotErrorBoundary>
      )}
    </>
  );
}

