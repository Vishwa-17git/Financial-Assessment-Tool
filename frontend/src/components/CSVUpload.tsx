import React, { useState } from 'react';
import { Upload, AlertCircle, CheckCircle } from 'lucide-react';

interface CSVUploadProps {
  onUploadSuccess: (data: any) => void;
}

export const CSVUpload: React.FC<CSVUploadProps> = ({ onUploadSuccess }) => {
  const [isDragging, setIsDragging] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);
  const [fileName, setFileName] = useState<string | null>(null);

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleFile = async (file: File) => {
    if (!file.name.endsWith('.csv')) {
      setError('Please upload a CSV file');
      return;
    }

    setIsLoading(true);
    setError(null);
    setSuccess(false);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://127.0.0.1:8000/api/upload', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Upload failed');
      }

      const data = await response.json();
      setFileName(file.name);
      setSuccess(true);
      onUploadSuccess(data);

      // Clear success message after 3 seconds
      setTimeout(() => setSuccess(false), 3000);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    } finally {
      setIsLoading(false);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);

    const files = e.dataTransfer.files;
    if (files.length > 0) {
      handleFile(files[0]);
    }
  };

  const handleFileInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.currentTarget.files;
    if (files && files.length > 0) {
      handleFile(files[0]);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-8 border-2 border-dashed border-blue-300 hover:border-blue-500 transition-colors">
      <div
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        className="text-center cursor-pointer"
      >
        <div className="mb-4 flex justify-center">
          <Upload className="w-12 h-12 text-blue-600" />
        </div>
        
        <h3 className="text-lg font-semibold text-gray-800 mb-2">
          Upload Financial Data
        </h3>
        
        <p className="text-gray-600 mb-4">
          Drag and drop your CSV file here or click to select
        </p>

        <input
          type="file"
          accept=".csv"
          onChange={handleFileInputChange}
          disabled={isLoading}
          className="hidden"
          id="csv-input"
        />

        <label
          htmlFor="csv-input"
          className="inline-block px-6 py-2 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Uploading...' : 'Select CSV File'}
        </label>

        {isDragging && (
          <div className="mt-4 p-4 bg-blue-50 border border-blue-200 rounded text-blue-700">
            Drop your CSV file here
          </div>
        )}
      </div>

      {/* Status Messages */}
      <div className="mt-4">
        {error && (
          <div className="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded text-red-700">
            <AlertCircle className="w-5 h-5" />
            <span>{error}</span>
          </div>
        )}

        {success && fileName && (
          <div className="flex items-center gap-2 p-3 bg-green-50 border border-green-200 rounded text-green-700">
            <CheckCircle className="w-5 h-5" />
            <span>Successfully uploaded: {fileName}</span>
          </div>
        )}
      </div>

      {/* File Format Info */}
      <div className="mt-6 p-4 bg-gray-50 rounded border border-gray-200">
        <h4 className="font-semibold text-gray-800 mb-2">CSV Format Requirements:</h4>
        <ul className="text-sm text-gray-600 space-y-1">
          <li>• Required columns: Company Name, Revenue, Net Profit, Current Assets, Current Liabilities</li>
          <li>• Optional columns: Total Assets, Total Liabilities, Inventory, Accounts Receivable</li>
          <li>• File size: Maximum 50 MB</li>
          <li>• Sample: company,revenue,netprofit,currentassets,currentliabilities</li>
        </ul>
      </div>
    </div>
  );
};
