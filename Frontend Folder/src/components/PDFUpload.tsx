import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { uploadPDF } from '../utils/api';

const PDFUpload: React.FC = () => {
  const [pdfFile, setPdfFile] = useState<File | null>(null);
  const navigate = useNavigate();

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file && file.type === 'application/pdf') {
      setPdfFile(file);
    } else {
      alert('Please select a valid PDF file.');
    }
  };

  const handleExplainPDF = async () => {
    if (pdfFile) {
      try {
        const response = await uploadPDF(pdfFile);
        // Assuming response contains videoUrl; adjust based on actual API response structure
        navigate('/explain-pdf', { state: { videoUrl: response.videoUrl } });
      } catch (error) {
        alert('Error uploading PDF. Please try again.');
      }
    } else {
      alert('Please upload a PDF first.');
    }
  };

  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div className="text-center">
        <h2 className="text-2xl font-bold text-zinc-800 mb-6">Upload Your PDF</h2>
        <div className="mb-6">
          <input
            type="file"
            accept=".pdf"
            onChange={handleFileChange}
            className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-indigo-50 file:text-indigo-700 hover:file:bg-indigo-100"
          />
        </div>
        <button
          id="explain-btn"
          onClick={handleExplainPDF}
          className="inline-flex items-center px-8 py-4 bg-indigo-600 text-white font-semibold rounded-lg shadow-lg hover:bg-indigo-700 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2"
        >
          Explain PDF
        </button>
      </div>
    </section>
  );
};

export default PDFUpload;