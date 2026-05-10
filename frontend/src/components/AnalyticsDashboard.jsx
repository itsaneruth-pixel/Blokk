import React from 'react';
import { Target, Zap, Clock } from 'lucide-react';

const AnalyticsDashboard = ({ analytics }) => {
  const stats = [
    {
      label: 'Completion Rate',
      value: `${analytics?.completion_rate || 0}%`,
      icon: Target,
      color: 'text-emerald-600',
      bg: 'bg-emerald-50'
    },
    {
      label: 'Focus Hours',
      value: analytics?.focus_hours || 0,
      icon: Clock,
      color: 'text-indigo-600',
      bg: 'bg-indigo-50'
    },
    {
      label: 'Productivity Score',
      value: analytics?.productivity_score || 0,
      icon: Zap,
      color: 'text-amber-600',
      bg: 'bg-amber-50'
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
      {stats.map((stat, i) => (
        <div key={i} className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 flex items-center gap-4">
          <div className={`p-3 rounded-xl ${stat.bg} ${stat.color}`}>
            <stat.icon className="w-6 h-6" />
          </div>
          <div>
            <p className="text-sm font-medium text-slate-500">{stat.label}</p>
            <p className="text-2xl font-bold text-slate-800">{stat.value}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default AnalyticsDashboard;
