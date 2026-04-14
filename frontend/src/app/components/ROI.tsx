import { motion } from 'motion/react';

const stats = [
  { number: '94 400%', label: 'ROI estimé', desc: 'Pour 5€/mois investis' },
  { number: '80%', label: 'Questions résolues', desc: 'Sans intervention humaine' },
  { number: '+16%', label: 'Taux de conversion', desc: 'Grâce à la relance panier' },
  { number: '24h/7j', label: 'Disponibilité', desc: 'Jamais hors ligne' },
];

export function ROI() {
  return (
    <section className="bg-gray-900 py-24 px-6">
      <div className="max-w-5xl mx-auto text-center">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          viewport={{ once: true }}
        >
          <span className="text-pink-400 text-sm font-semibold uppercase tracking-widest">
            Impact Business
          </span>
          <h2 className="text-4xl font-extrabold text-white mt-3 mb-4">
            Bloom, c'est rentable dès le 1er jour
          </h2>
          <p className="text-gray-400 text-lg max-w-2xl mx-auto mb-16">
            Un agent support humain coûte ~2 000€/mois. Bloom gère 80% des questions pour 5€/mois.
          </p>
        </motion.div>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
          {stats.map((stat, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
              viewport={{ once: true }}
              className="bg-gray-800 rounded-2xl p-6 text-center"
            >
              <div className="text-3xl font-extrabold text-pink-400 mb-2">
                {stat.number}
              </div>
              <div className="text-white font-semibold text-sm mb-1">
                {stat.label}
              </div>
              <div className="text-gray-400 text-xs">
                {stat.desc}
              </div>
            </motion.div>
          ))}
        </div>

        <motion.p
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          transition={{ duration: 0.6, delay: 0.5 }}
          viewport={{ once: true }}
          className="text-gray-500 text-xs mt-8"
        >
          * Estimations basées sur un coût support humain de 2 000€/mois
        </motion.p>
      </div>
    </section>
  );
}