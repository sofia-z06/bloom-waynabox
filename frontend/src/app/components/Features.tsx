import { motion } from 'motion/react';

interface Feature {
  icon: string;
  title: string;
  description: string;
}

const features: Feature[] = [
  {
    icon: '✈️',
    title: 'Vol & Hôtel inclus',
    description: 'Tout est pris en charge pour ton confort',
  },
  {
    icon: '🔐',
    title: 'Garantie confiance',
    description: "Annulation gratuite jusqu'à 7 jours avant",
  },
  {
    icon: '🌟',
    title: 'Expériences locales',
    description: 'Vivre comme les locaux, pas comme un touriste',
  },
  {
    icon: '💬',
    title: 'Support 24/7',
    description: 'Bloom est toujours là pour toi',
  },
];

export function Features() {
  return (
    <section id="features" className="py-24 px-6 bg-gradient-to-b from-white to-pink-50">
      <div className="max-w-6xl mx-auto">
        <motion.h2
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="text-5xl font-extrabold text-center text-gray-900 mb-16"
        >
          Pourquoi choisir Waynabox ?
        </motion.h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              className="text-center"
            >
              <div className="text-6xl mb-4">{feature.icon}</div>
              <h3 className="text-xl font-bold text-gray-900 mb-3">{feature.title}</h3>
              <p className="text-gray-600">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
