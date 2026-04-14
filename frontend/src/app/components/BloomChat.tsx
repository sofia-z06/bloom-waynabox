import { useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { X, Send } from 'lucide-react';

interface Message {
  text: string;
  isBot: boolean;
}

interface BloomChatProps {
  isOpen: boolean;
  onToggle: () => void;
}

const BACKEND_URL = import.meta.env.VITE_API_URL;

export function BloomChat({ isOpen, onToggle }: BloomChatProps) {
  const [messages, setMessages] = useState<Message[]>([
    {
      text: 'Salut ! Je suis Bloom. Tu cherches un voyage ou tu veux offrir une surprise ?',
      isBot: true,
    },
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<string | null>(null);

  const handleSend = async () => {
    if (!inputValue.trim() || isLoading) return;

    const userMessage = inputValue;
    setInputValue('');
    setMessages((prev) => [...prev, { text: userMessage, isBot: false }]);
    setIsLoading(true);

    try {
      const response = await fetch(`${BACKEND_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: 'web-user-1',
          message: userMessage,
          conversation_id: conversationId,
        }),
      });

      const data = await response.json();
      setConversationId(data.conversation_id);
      setMessages((prev) => [...prev, { text: data.bot_response, isBot: true }]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { text: "Oups, je suis indisponible pour le moment. Réessaie !", isBot: true },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            transition={{ duration: 0.2 }}
            className="fixed bottom-24 right-6 w-[380px] h-[500px] bg-white rounded-xl shadow-2xl overflow-hidden z-50 flex flex-col"
          >
            <div className="bg-gradient-to-r from-pink-500 to-orange-500 p-4 flex items-center justify-between">
              <div className="text-white font-bold">🌸 Bloom - Assistant Waynabox</div>
              <button onClick={onToggle} className="text-white hover:bg-white/20 rounded-full p-1 transition-colors">
                <X size={20} />
              </button>
            </div>

            <div className="flex-1 p-4 overflow-y-auto bg-gray-50 space-y-4">
              {messages.map((message, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.3 }}
                  className={`flex ${message.isBot ? 'justify-start' : 'justify-end'}`}
                >
                  <div className={`max-w-[80%] p-3 rounded-lg ${
                    message.isBot
                      ? 'bg-white border border-gray-200 text-gray-800'
                      : 'bg-gradient-to-r from-pink-500 to-orange-500 text-white'
                  }`}>
                    {message.text}
                  </div>
                </motion.div>
              ))}

              {isLoading && (
                <div className="flex justify-start">
                  <div className="bg-white border border-gray-200 text-gray-800 p-3 rounded-lg">
                    <span>Bloom est en train d'écrire...</span>
                  </div>
                </div>
              )}
            </div>

            <div className="p-4 border-t border-gray-200 bg-white">
              <div className="flex gap-2">
                <input
                  type="text"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                  placeholder="Écris ton message..."
                  className="flex-1 px-4 py-2 border border-gray-300 rounded-full focus:outline-none focus:ring-2 focus:ring-pink-500"
                  disabled={isLoading}
                />
                <button
                  onClick={handleSend}
                  disabled={isLoading}
                  className="bg-gradient-to-r from-pink-500 to-orange-500 text-white p-2 rounded-full hover:shadow-lg transition-all hover:scale-105 disabled:opacity-50"
                >
                  <Send size={20} />
                </button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {!isOpen && (
        <motion.button
          onClick={onToggle}
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
          className="fixed bottom-6 right-6 w-16 h-16 bg-gradient-to-r from-pink-500 to-orange-500 text-white rounded-full shadow-2xl z-50 flex items-center justify-center text-3xl"
        >
          💬
        </motion.button>
      )}
    </>
  );
}