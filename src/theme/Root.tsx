import React from 'react';

// Lazy load chatbot to prevent crashes
let Chatbot: React.ComponentType<{ apiUrl?: string }> | null = null;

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
  // Only load chatbot in browser (not during SSR)
  const [isClient, setIsClient] = React.useState(false);
  const [apiUrl, setApiUrl] = React.useState<string>('http://localhost:8000');
  const [chatbotLoaded, setChatbotLoaded] = React.useState(false);

  React.useEffect(() => {
    setIsClient(true);
    
    // Get API URL - automatically detect production vs development
    if (typeof window !== 'undefined') {
      const isProduction = window.location.hostname.includes('github.io');
      
      if (isProduction) {
        // ⚠️ UPDATE THIS with your deployed backend URL after deploying to Railway/Render
        // Example: 'https://your-app-name.railway.app'
        // Or set it via environment variable
        const backendUrl = process.env.REACT_APP_API_URL || 'https://physical-ai-humanoid-robotics-production-a9b3.up.railway.app';
        setApiUrl(backendUrl);
      } else {
        // Development - use localhost
        setApiUrl('http://localhost:8000');
      }

      // Lazy load chatbot component with error handling
      if (!Chatbot) {
        try {
          import('@site/src/components/Chatbot')
            .then((module) => {
              Chatbot = module.default;
              setChatbotLoaded(true);
            })
            .catch((error) => {
              console.error('Failed to load chatbot:', error);
              // Don't crash - just don't show chatbot
            });
        } catch (error) {
          console.error('Error importing chatbot:', error);
          // Don't crash - just don't show chatbot
        }
      } else {
        setChatbotLoaded(true);
      }
    }
  }, []);

  return (
    <>
      {children}
      {isClient && chatbotLoaded && Chatbot && (
        <ChatbotErrorBoundary>
          <Chatbot apiUrl={apiUrl} />
        </ChatbotErrorBoundary>
      )}
    </>
  );
}

