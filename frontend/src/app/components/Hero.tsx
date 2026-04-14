import { motion } from 'motion/react';

export function Hero() {
  return (
    <section className="relative min-h-screen w-full overflow-hidden pt-16">
      {/* Full-bleed gradient background */}
      <div className="absolute inset-0 bg-gradient-to-br from-pink-100 via-orange-50 to-orange-100" />

      {/* Hero image */}
      <div className="absolute inset-0 opacity-20">
        <img
          src="https://images.unsplash.com/photo-1770242558497-7d2fc90696a1?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=1920"
          alt=""
          className="w-full h-full object-cover"
        />
      </div>

      {/* Content */}
      <div className="relative z-10 max-w-4xl mx-auto px-6 py-32 text-center">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2 }}
        >
          <h1 className="text-6xl md:text-7xl font-extrabold text-gray-900 mb-6 leading-tight">
            🌍 Découvre un voyage qui te surprendra
          </h1>
        </motion.div>

        <motion.p
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.4 }}
          className="text-xl md:text-2xl text-gray-700 mb-12 max-w-2xl mx-auto"
        >
          Laisse nous t'organiser une aventure unique. Destination secrète jusqu'à 48h avant le départ!
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.6 }}
          className="flex flex-col sm:flex-row gap-4 justify-center"
        >
          <a
            href="#offers"
            className="bg-gradient-to-r from-pink-500 to-orange-500 text-white px-8 py-4 rounded-full text-lg hover:shadow-2xl transition-all duration-300 hover:scale-105"
          >
            Réserver maintenant
          </a>
          <a
            href="#features"
            className="bg-white text-pink-500 border-2 border-pink-500 px-8 py-4 rounded-full text-lg hover:bg-pink-50 transition-all duration-300 hover:scale-105"
          >
            En savoir plus
          </a>
        </motion.div>
      </div>
    </section>
  );
}