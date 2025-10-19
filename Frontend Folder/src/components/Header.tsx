import React from 'react';
    import { Link } from 'react-router-dom';

    const Header: React.FC = () => {
      return (
        <header className="w-full bg-white border-b border-slate-100">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between items-center py-8 sm:py-12">
              <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-indigo-600 tracking-tight">
                AI Tutor
              </h1>
              <nav className="flex space-x-6">
                <Link
                  to="/"
                  className="text-lg font-medium text-zinc-800 hover:text-indigo-600 transition-colors duration-200"
                >
                  Home
                </Link>
                <Link
                  to="/about"
                  className="text-lg font-medium text-zinc-800 hover:text-indigo-600 transition-colors duration-200"
                >
                  About
                </Link>
              </nav>
            </div>
          </div>
        </header>
      );
    };

    export default Header;