import React, { useState } from 'react';
import { BarChart, Bar, AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { CSVUpload } from './CSVUpload';

interface DashboardProps {
  healthScore: number;
  riskLevel: string;
  percentile: number;
  components: {
    liquidity: number;
    profitability: number;
    solvency: number;
    efficiency: number;
    growth: number;
  };
}

export const Dashboard: React.FC<DashboardProps> = ({
  healthScore: initialScore,
  riskLevel: initialRiskLevel,
  percentile: initialPercentile,
  components: initialComponents,
}) => {
  const [healthScore, setHealthScore] = useState(initialScore);
  const [riskLevel, setRiskLevel] = useState(initialRiskLevel);
  const [percentile, setPercentile] = useState(initialPercentile);
  const [components, setComponents] = useState(initialComponents);
  const [showUpload, setShowUpload] = useState(false);

  const handleUploadSuccess = (data: any) => {
    if (data.health_score !== undefined) {
      setHealthScore(data.health_score);
    }
    if (data.risk_level !== undefined) {
      setRiskLevel(data.risk_level);
    }
    if (data.percentile !== undefined) {
      setPercentile(data.percentile);
    }
    if (data.components !== undefined) {
      setComponents(data.components);
    }
    setShowUpload(false);
  };

  const riskColor = riskLevel === 'low' ? 'green' : riskLevel === 'medium' ? 'orange' : 'red';

  const componentData = Object.entries(components).map(([key, value]) => ({
    name: key.charAt(0).toUpperCase() + key.slice(1),
    score: value,
  }));

  return (
    <div className="p-8 bg-gradient-to-br from-blue-50 to-indigo-50 min-h-screen">
      {/* Upload Section */}
      {showUpload ? (
        <div className="mb-8">
          <button
            onClick={() => setShowUpload(false)}
            className="mb-4 px-4 py-2 text-sm text-gray-600 hover:text-gray-800 font-medium"
          >
            ← Back to Dashboard
          </button>
          <CSVUpload onUploadSuccess={handleUploadSuccess} />
        </div>
      ) : (
        <>
          <div className="mb-6 flex justify-between items-center">
            <h1 className="text-3xl font-bold text-gray-800">Financial Health Assessment</h1>
            <button
              onClick={() => setShowUpload(true)}
              className="px-6 py-2 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition-colors"
            >
              📁 Upload CSV Data
            </button>
          </div>

          {/* Health Score Card */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white rounded-lg shadow-lg p-6 border-t-4 border-blue-600">
              <h3 className="text-gray-500 text-sm font-semibold mb-2">FINANCIAL HEALTH SCORE</h3>
              <div className="flex items-end justify-between">
                <div>
                  <div className="text-5xl font-bold text-blue-600">{healthScore}</div>
                  <p className="text-gray-600 text-sm mt-2">/100</p>
                </div>
                <div className="text-right">
                  <div className={`text-lg font-bold text-${riskColor}-600`}>{riskLevel.toUpperCase()}</div>
                  <p className="text-gray-500 text-xs">Risk Level</p>
                </div>
              </div>
            </div>

            {/* Percentile Card */}
            <div className="bg-white rounded-lg shadow-lg p-6 border-t-4 border-purple-600">
              <h3 className="text-gray-500 text-sm font-semibold mb-2">INDUSTRY POSITION</h3>
              <div className="flex items-end justify-between">
                <div>
                  <div className="text-5xl font-bold text-purple-600">{percentile}</div>
                  <p className="text-gray-600 text-sm mt-2">Percentile</p>
                </div>
                <div className="text-right text-xs text-gray-500">
                  <p>You're better than</p>
                  <p className="font-bold">{percentile}% of peers</p>
                </div>
              </div>
            </div>

            {/* Growth Card */}
            <div className="bg-white rounded-lg shadow-lg p-6 border-t-4 border-green-600">
              <h3 className="text-gray-500 text-sm font-semibold mb-2">COMPONENT BREAKDOWN</h3>
              <div className="space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Highest: Growth</span>
                  <span className="font-bold text-green-600">{components.growth}/100</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Lowest: Liquidity</span>
                  <span className="font-bold text-orange-600">{components.liquidity}/100</span>
                </div>
              </div>
            </div>
          </div>

          {/* Component Scores Chart */}
          <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
            <h4 className="text-lg font-bold text-gray-800 mb-4">Score Breakdown by Component</h4>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={componentData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Bar dataKey="score" fill="#3b82f6" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          {/* Key Metrics */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h4 className="text-lg font-bold text-gray-800 mb-4">⚠️ Key Risks Detected</h4>
              <ul className="space-y-2">
                <li className="text-sm text-gray-700">🔴 High leverage (D/E: 2.8x)</li>
                <li className="text-sm text-gray-700">🟠 Slow receivables (DSO: 68 days)</li>
                <li className="text-sm text-gray-700">🟠 High operating expenses (18% of revenue)</li>
              </ul>
            </div>

            <div className="bg-white rounded-lg shadow-lg p-6">
              <h4 className="text-lg font-bold text-gray-800 mb-4">✅ Key Strengths</h4>
              <ul className="space-y-2">
                <li className="text-sm text-gray-700">🟢 Strong growth (+18% YoY revenue)</li>
                <li className="text-sm text-gray-700">🟢 Healthy profitability (8.2% net margin)</li>
                <li className="text-sm text-gray-700">🟢 Growing faster than peers</li>
              </ul>
            </div>
          </div>
        </>
      )}
    </div>
  );
};
