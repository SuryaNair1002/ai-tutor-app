import React from 'react';

const Footer: React.FC = () => {
  return (
    <footer className="bg-white border-t border-slate-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center">
          <div className="mb-8">
            <h4 className="text-2xl font-bold text-indigo-600 mb-4">AI Tutor</h4>
            <p className="text-slate-400 max-w-md mx-auto">
              Empowering learners worldwide with intelligent, personalized education.
            </p>
          </div>
          
          <div className="border-t border-slate-100 pt-8">
            <p className="text-sm text-slate-400">
              © 2025 AI Tutor. All rights reserved. | 
              <a href="#" className="hover:text-indigo-600 transition-colors duration-200 ml-1">Privacy Policy</a> | 
              <a href="#" className="hover:text-indigo-600 transition-colors duration-200 ml-1">Terms of Service</a>
            </p>
            <p className="text-sm text-slate-400 mt-2">
              Built with ❤️ by <a rel="nofollow" target="_blank" href="https://meku.dev" className="text-indigo-600 hover:text-indigo-700 transition-colors duration-200">Meku.dev</a>
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;