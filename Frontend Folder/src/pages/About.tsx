import React from 'react';
import { motion } from 'framer-motion';
import { BookOpen, Brain, Zap, Users } from 'lucide-react';
import Header from '../components/Header';
import Footer from '../components/Footer';

const About: React.FC = () => {
  const features = [
    {
      icon: Brain,
      title: "Intelligent Learning",
      description: "Personalized AI-powered tutoring that adapts to your learning style and pace."
    },
    {
      icon: BookOpen,
      title: "Comprehensive Subjects",
      description: "Master any subject with our extensive curriculum and expert guidance."
    },
    {
      icon: Zap,
      title: "Instant Feedback",
      description: "Get immediate responses and corrections to accelerate your learning journey."
    },
    {
      icon: Users,
      title: "24/7 Availability",
      description: "Learn anytime, anywhere with round-the-clock AI tutoring support."
    }
  ];

  return (
    <div className="min-h-screen flex flex-col bg-white">
      <Header />
      <main className="flex-1 bg-white">
        {/* Hero Section */}
        <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-24 lg:py-32">
          <div className="text-center">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              className="max-w-4xl mx-auto"
            >
              <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-zinc-800 mb-6 leading-tight">
                Revolutionize Your Learning with{' '}
                <span className="text-indigo-600">AI-Powered Tutoring</span>
              </h2>
              <p className="text-lg sm:text-xl text-slate-400 mb-12 max-w-2xl mx-auto leading-relaxed">
                Experience personalized education that adapts to your unique learning style. 
                Our advanced AI tutor provides instant feedback and guidance across all subjects.
              </p>
              <motion.button
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                className="inline-flex items-center px-8 py-4 bg-indigo-600 text-white font-semibold rounded-lg shadow-lg hover:bg-indigo-700 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2"
              >
                Start Learning Today
              </motion.button>
            </motion.div>
          </div>
        </section>

        {/* Features Section */}
        <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-20">
          <div className="text-center mb-16">
            <h3 className="text-2xl sm:text-3xl font-bold text-zinc-800 mb-4">
              Why Choose AI Tutor?
            </h3>
            <p className="text-lg text-slate-400 max-w-2xl mx-auto">
              Discover the features that make our AI tutoring platform the perfect choice for learners of all levels.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                className="text-center p-6 rounded-xl bg-white border border-slate-100 hover:shadow-lg transition-shadow duration-300"
              >
                <div className="inline-flex items-center justify-center w-16 h-16 bg-indigo-100 rounded-full mb-6">
                  <feature.icon className="w-8 h-8 text-indigo-600" />
                </div>
                <h4 className="text-xl font-semibold text-zinc-800 mb-3">
                  {feature.title}
                </h4>
                <p className="text-slate-400 leading-relaxed">
                  {feature.description}
                </p>
              </motion.div>
            ))}
          </div>
        </section>

        {/* CTA Section */}
        <section className="bg-indigo-50 py-16 sm:py-20">
          <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
            >
              <h3 className="text-2xl sm:text-3xl font-bold text-zinc-800 mb-6">
                Ready to Transform Your Learning Experience?
              </h3>
              <p className="text-lg text-slate-400 mb-8 max-w-2xl mx-auto">
                Join thousands of students who have already discovered the power of AI-driven education.
              </p>
              <motion.button
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                className="inline-flex items-center px-8 py-4 bg-blue-500 text-white font-semibold rounded-lg shadow-lg hover:bg-blue-600 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2"
              >
                Get Started Now
              </motion.button>
            </motion.div>
          </div>
        </section>
      </main>
      <Footer />
    </div>
  );
};

export default About;