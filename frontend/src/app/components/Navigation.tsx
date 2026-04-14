import { useState } from 'react';

interface NavigationProps {
  onOpenChat: () => void;
}

export function Navigation({ onOpenChat }: NavigationProps) {
  const [isScrolled, setIsScrolled] = useState(false);

  useState(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 10);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  });

  return (
    <nav
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        isScrolled ? 'bg-white/95 backdrop-blur-sm shadow-sm' : 'bg-white'
      } border-b border-gray-100`}
    >
      <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
        <div className="text-2xl font-extrabold bg-gradient-to-r from-pink-500 to-orange-500 bg-clip-text text-transparent">
          Waynabox
        </div>

        <div className="hidden md:flex items-center gap-8">
          <a href="#offers" className="text-gray-600 hover:text-gray-900 transition-colors">
            Nos offres
          </a>
          <a href="#features" className="text-gray-600 hover:text-gray-900 transition-colors">
            Pourquoi nous
          </a>
          <a href="#faq" className="text-gray-600 hover:text-gray-900 transition-colors">
            FAQ
          </a>
          <a href="#contact" className="text-gray-600 hover:text-gray-900 transition-colors">
            Contact
          </a>
        </div>

        <button
          onClick={onOpenChat}
          className="bg-gradient-to-r from-pink-500 to-orange-500 text-white px-6 py-2.5 rounded-full hover:shadow-lg transition-all duration-300 hover:scale-105"
        >
          Chat avec Bloom
        </button>
      </div>
    </nav>
  );
}
