import { useState } from 'react';
import { Navigation } from './components/Navigation';
import { Hero } from './components/Hero';
import { OffersGrid } from './components/OffersGrid';
import { Features } from './components/Features';
import { BloomChat } from './components/BloomChat';
import { Footer } from './components/Footer';
import { ROI } from './components/ROI';

export default function App() {
  const [isChatOpen, setIsChatOpen] = useState(false);

  return (
    <div className="min-h-screen bg-white">
      <Navigation onOpenChat={() => setIsChatOpen(true)} />
      <Hero />
      <OffersGrid />
      <Features />
      <ROI />
      <Footer />
      <BloomChat isOpen={isChatOpen} onToggle={() => setIsChatOpen(!isChatOpen)} />
    </div>
  );
}