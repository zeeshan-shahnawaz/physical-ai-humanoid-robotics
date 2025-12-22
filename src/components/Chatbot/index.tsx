import React, { useState, useRef, useEffect } from 'react';
import styles from './styles.module.css';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  sources?: Array<{ location: string; text: string }>;
}

interface ChatbotProps {
  apiUrl?: string;
}

export default function Chatbot({ apiUrl = 'http://localhost:8000' }: ChatbotProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [selectedText, setSelectedText] = useState<string>('');
  const [error, setError] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const chatContainerRef = useRef<HTMLDivElement>(null);

  // Get selected text from page
  useEffect(() => {
    const handleSelection = () => {
      const selection = window.getSelection();
      if (selection && selection.toString().trim()) {
        setSelectedText(selection.toString().trim());
      } else {
        setSelectedText('');
      }
    };

    document.addEventListener('mouseup', handleSelection);
    document.addEventListener('keyup', handleSelection);

    return () => {
      document.removeEventListener('mouseup', handleSelection);
      document.removeEventListener('keyup', handleSelection);
    };
  }, []);

  // Create session on mount - only if apiUrl is valid
  useEffect(() => {
    if (!apiUrl || apiUrl.includes('localhost')) {
      // Don't try to create session if backend isn't available
      console.log('Skipping session creation - backend not available');
      return;
    }
    
    createSession().catch((error) => {
      console.error('Failed to create session:', error);
      // Don't crash if session creation fails - chatbot will still work
      setError('Backend not available. Chatbot may not work properly.');
    });
  }, [apiUrl]);

  // Scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const createSession = async () => {
    if (!apiUrl || apiUrl.includes('localhost')) {
      // Don't try to create session if backend isn't available
      setSessionId(`temp-${Date.now()}`);
      return;
    }
    
    try {
      // Add timeout for fetch
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 second timeout
      
      const response = await fetch(`${apiUrl}/api/chat/session`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        signal: controller.signal,
      });
      
      clearTimeout(timeoutId);
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const data = await response.json();
      setSessionId(data.session_id);
      setError(null);
    } catch (error: any) {
      console.error('Failed to create session:', error);
      // Don't show error to user - just use temp session
      setSessionId(`temp-${Date.now()}`);
      // Only set error if it's not a timeout or network error
      if (error.name !== 'AbortError' && error.name !== 'TypeError') {
        setError('Backend not available. Chatbot may have limited functionality.');
      }
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    const userMessage: Message = {
      role: 'user',
      content: input,
    };

    setMessages((prev) => [...prev, userMessage]);
    const messageToSend = input;
    setInput('');
    setLoading(true);

    // Create session if we don't have one
    let currentSessionId = sessionId;
    if (!currentSessionId) {
      try {
        const sessionResponse = await fetch(`${apiUrl}/api/chat/session`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
        });
        if (!sessionResponse.ok) {
          throw new Error(`HTTP error! status: ${sessionResponse.status}`);
        }
        const sessionData = await sessionResponse.json();
        currentSessionId = sessionData.session_id;
        setSessionId(currentSessionId);
        setError(null);
      } catch (error) {
        console.error('Failed to create session:', error);
        setError('Backend not available. Make sure backend is running on http://localhost:8000');
        const errorMessage: Message = {
          role: 'assistant',
          content: 'Unable to connect to the chatbot service. Please check if the backend is running.',
        };
        setMessages((prev) => [...prev, errorMessage]);
        setLoading(false);
        return;
      }
    }

    try {
      console.log('Sending request to backend...', { apiUrl, message: messageToSend });
      
      // Add timeout (60 seconds for AI response)
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 60000);
      
      const response = await fetch(`${apiUrl}/api/chat/message`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: messageToSend,
          session_id: currentSessionId,
          selected_text: selectedText || undefined,
          conversation_history: messages.slice(-5).map((m) => ({
            role: m.role,
            content: m.content,
          })),
        }),
        signal: controller.signal,
      });

      clearTimeout(timeoutId);
      
      console.log('Response received:', { status: response.status, ok: response.ok });

      if (!response.ok) {
        const errorText = await response.text();
        console.error('Backend error:', response.status, errorText);
        throw new Error(`Server error: ${response.status}. ${errorText}`);
      }

      const data = await response.json();
      console.log('Response data:', data);
      
      if (!data.answer) {
        console.error('No answer in response:', data);
        throw new Error('Invalid response from server');
      }

      const assistantMessage: Message = {
        role: 'assistant',
        content: data.answer || 'Sorry, I could not generate a response.',
        sources: data.sources,
      };

      setMessages((prev) => [...prev, assistantMessage]);
      setSelectedText(''); // Clear selection after use
    } catch (error: any) {
      console.error('Error sending message:', error);
      let errorMessage = 'Sorry, I encountered an error. Please try again.';
      
      if (error.name === 'AbortError') {
        errorMessage = 'Request timed out. The AI is taking too long to respond. Please try again.';
      } else if (error.message) {
        errorMessage = `Error: ${error.message}`;
      }
      
      const errorMsg: Message = {
        role: 'assistant',
        content: errorMessage,
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <>
      {/* Chatbot Button */}
      <button
        className={styles.chatbotButton}
        onClick={() => setIsOpen(!isOpen)}
        aria-label="Open chatbot"
      >
        <svg
          width="24"
          height="24"
          viewBox="0 0 24 24"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path
            d="M20 2H4C2.9 2 2 2.9 2 4V22L6 18H20C21.1 18 22 17.1 22 16V4C22 2.9 21.1 2 20 2Z"
            fill="currentColor"
          />
        </svg>
      </button>

      {/* Chatbot Window */}
      {isOpen && (
        <div className={styles.chatbotContainer} ref={chatContainerRef}>
          <div className={styles.chatbotHeader}>
            <h3>Textbook Assistant</h3>
            <button
              className={styles.closeButton}
              onClick={() => setIsOpen(false)}
              aria-label="Close chatbot"
            >
              ×
            </button>
          </div>

          {selectedText && (
            <div className={styles.selectedTextBanner}>
              <strong>Selected text:</strong> {selectedText.substring(0, 100)}
              {selectedText.length > 100 ? '...' : ''}
            </div>
          )}

          <div className={styles.messagesContainer}>
            {messages.length === 0 && (
              <div className={styles.welcomeMessage}>
                <p>👋 Hi! I'm your textbook assistant.</p>
                <p>Ask me anything about Physical AI & Humanoid Robotics!</p>
                <p className={styles.hint}>
                  💡 Tip: Select text on the page to ask questions about it.
                </p>
              </div>
            )}

            {messages.map((message, index) => (
              <div
                key={index}
                className={`${styles.message} ${
                  message.role === 'user' ? styles.userMessage : styles.assistantMessage
                }`}
              >
                <div className={styles.messageContent}>
                  {message.content}
                </div>
                {message.sources && message.sources.length > 0 && (
                  <div className={styles.sources}>
                    <strong>Sources:</strong>
                    {message.sources.map((source, idx) => (
                      <div key={idx} className={styles.source}>
                        📖 {source.location}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}

            {loading && (
              <div className={`${styles.message} ${styles.assistantMessage}`}>
                <div className={styles.loading}>
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          <div className={styles.inputContainer}>
            <textarea
              className={styles.input}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask a question about the textbook..."
              rows={2}
              disabled={loading}
            />
            <button
              className={styles.sendButton}
              onClick={(e) => {
                e.preventDefault();
                e.stopPropagation();
                sendMessage();
              }}
              disabled={loading || !input.trim()}
              type="button"
            >
              {loading ? 'Sending...' : 'Send'}
            </button>
          </div>
        </div>
      )}
    </>
  );
}

