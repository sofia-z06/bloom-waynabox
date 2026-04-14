import { motion } from 'motion/react';

interface Offer {
  emoji: string;
  title: string;
  description: string;
  price: string;
  image: string;
}

const offers: Offer[] = [
  {
    emoji: '🇪🇺',
    title: 'Sorpresa Europa',
    description: 'Une ville européenne magique',
    price: 'À partir de 125€',
    image: 'https://images.unsplash.com/photo-1524401204522-ca186dd1f199?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=800',
  },
  {
    emoji: '🌎',
    title: 'Sorpresa América',
    description: "L'aventure sud-américaine",
    price: 'À partir de 199€',
    image: 'https://images.unsplash.com/photo-1759340875580-0806e4f898d8?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=800',
  },
  {
    emoji: '🏝️',
    title: 'Isla Sorpresa',
    description: 'Une île paradisiaque aux Caraïbes',
    price: 'À partir de 249€',
    image: 'https://images.unsplash.com/photo-1653730442000-c1514b290be3?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=800',
  },
  {
    emoji: '🎁',
    title: 'Box Cadeau',
    description: 'Le cadeau parfait',
    price: 'À partir de 99€',
    image: 'https://images.unsplash.com/photo-1762094769338-f08bab7738ad?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=800',
  },
];

export function OffersGrid() {
  return (
    <section id="offers" className="py-24 px-6 bg-white">
      <div className="max-w-7xl mx-auto">
        <motion.h2
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="text-5xl font-extrabold text-center text-gray-900 mb-16"
        >
          Nos offres surprise
        </motion.h2>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {offers.map((offer, index) => (
            <motion.div
              key={offer.title}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              whileHover={{ y: -8, scale: 1.02 }}
              className="bg-white rounded-xl shadow-md hover:shadow-2xl transition-all duration-300 overflow-hidden group"
            >
              <div className="relative h-56 overflow-hidden">
                <img
                  src={offer.image}
                  alt={offer.title}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                />
                <div className="absolute top-4 left-4 text-5xl">{offer.emoji}</div>
              </div>

              <div className="p-6">
                <h3 className="text-2xl font-bold text-gray-900 mb-2">{offer.title}</h3>
                <p className="text-gray-600 mb-4">{offer.description}</p>
                <div className="flex items-center justify-between">
                  <span className="text-xl font-bold text-pink-500">{offer.price}</span>
                  <button className="bg-sky-500 text-white px-6 py-2.5 rounded-full hover:bg-sky-600 transition-colors duration-300">
                    Explorer
                  </button>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
