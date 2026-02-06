import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import { Dashboard } from './components/Dashboard'

export default function App() {
  const defaultDashboardProps = {
    healthScore: 75,
    riskLevel: 'medium' as const,
    percentile: 65,
    components: {
      liquidity: 72,
      profitability: 78,
      solvency: 81,
      efficiency: 68,
      growth: 70,
    },
  };

  return (
    <Router>
      <AuthProvider>
        <Routes>
          <Route path="/" element={<Dashboard {...defaultDashboardProps} />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </AuthProvider>
    </Router>
  )
}
