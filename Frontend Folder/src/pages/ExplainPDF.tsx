import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import Header from '../components/Header';
import Footer from '../components/Footer';
import { askQuestion } from '../utils/api';

interface Message {
  text: string;
  isUser: boolean;
}

const ExplainPDF: React.FC = () => {
  const location = useLocation();
  const [videoUrl, setVideoUrl] = useState<string | null>(location.state?.videoUrl || null);
  const [sessionId, setSessionId] = useState<string | null>(location.state?.sessionId || null);
  const [loading, setLoading] = useState<boolean>(!videoUrl);
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');

  useEffect(() => {
    if (videoUrl) setLoading(false);
  }, [videoUrl]);

  const handleSendMessage = async () => {
    if (inputValue.trim()) {
      const userMessage = { text: inputValue.trim(), isUser: true };
      setMessages(prev => [...prev, userMessage]);
      setInputValue('');

      try {
        const response = await askQuestion(inputValue.trim(), sessionId);
        const botMessage = { text: response.answer_text, isUser: false };
        setMessages(prev => [...prev, botMessage]);
        if (response.videoUrl) setVideoUrl(response.videoUrl);
      } catch (error) {
        const errorMessage = { text: 'Error asking question. Please try again.', isUser: false };
        setMessages(prev => [...prev, errorMessage]);
      }
    }
  };

  const handleKeyPress = (event: React.KeyboardEvent<HTMLInputElement>) => {
    if (event.key === 'Enter') handleSendMessage();
  };

  return (
    <div className="min-h-screen flex flex-col bg-white">
      <Header />
      <main className="flex-1 bg-white flex">
        {/* Video Player */}
        <div className="flex-1 flex flex-col items-center justify-center p-8">
          <div className="w-full max-w-4xl h-96 bg-gray-200 border-2 border-dashed border-gray-400 rounded-lg flex items-center justify-center mb-4">
            {loading ? (
              <p className="text-gray-600 text-lg">Loading video...</p>
            ) : videoUrl ? (
              <video src={videoUrl} controls className="w-full h-full rounded-lg" />
            ) : (
              <p className="text-gray-600 text-lg">Video Player Placeholder</p>
            )}
          </div>
        </div>

        {/* Chat */}
        <div id="chat-container" className="w-80 bg-gray-50 border-l border-gray-200 p-4 flex flex-col">
          <div id="chat-window" className="flex-1 bg-white rounded-lg border border-gray-300 p-4 mb-4 overflow-y-auto">
            {messages.length === 0 ? (
              <p className="text-gray-600">Chat messages will appear here...</p>
            ) : (
              messages.map((message, index) => (
                <div
                  key={index}
                  className={`mb-2 p-2 rounded-lg ${
                    message.isUser
                      ? 'bg-blue-100 text-blue-900 self-end'
                      : 'bg-gray-100 text-gray-900'
                  }`}
                >
                  {message.text}
                </div>
              ))
            )}
          </div>
          <div className="flex">
            <input
              id="message-input"
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Type your message..."
              className="flex-1 px-3 py-2 border border-gray-300 rounded-l-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
            <button
              id="send-button"
              onClick={handleSendMessage}
              className="bg-indigo-600 text-white px-4 py-2 rounded-r-lg hover:bg-indigo-700 transition-colors focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              Send
            </button>
          </div>
        </div>
      </main>
      <Footer />
    </div>
  );
};

export default ExplainPDF;
