import React from 'react';
import { format } from 'date-fns';
import { Coffee, Briefcase } from 'lucide-react';

const ScheduleTimeline = ({ schedule }) => {
  if (!schedule || schedule.length === 0) {
    return (
      <div className="bg-white p-8 rounded-2xl shadow-sm border border-slate-100 flex flex-col items-center justify-center text-slate-400 italic">
        No tasks scheduled yet. Add tasks to see your timeline.
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
      <h2 className="text-xl font-bold mb-6 text-slate-800">Your AI-Generated Schedule</h2>
      <div className="space-y-4 relative before:absolute before:left-3 before:top-2 before:bottom-2 before:w-0.5 before:bg-slate-100">
        {schedule.map((block, index) => (
          <div key={index} className="relative pl-10">
            <div className={`absolute left-0 top-1/2 -translate-y-1/2 w-6 h-6 rounded-full flex items-center justify-center z-10 border-2 ${
              block.type === 'Recovery' ? 'bg-amber-50 border-amber-200 text-amber-600' : 'bg-indigo-50 border-indigo-200 text-indigo-600'
            }`}>
              {block.type === 'Recovery' ? <Coffee className="w-3 h-3" /> : <Briefcase className="w-3 h-3" />}
            </div>

            <div className={`p-4 rounded-xl border transition-all ${
              block.type === 'Recovery'
                ? 'bg-amber-50/50 border-amber-100'
                : 'bg-white border-slate-100 hover:shadow-md'
            }`}>
              <div className="flex justify-between items-start mb-1">
                <h3 className={`font-semibold ${block.type === 'Recovery' ? 'text-amber-800' : 'text-slate-800'}`}>
                  {block.title}
                </h3>
                <span className="text-xs font-medium text-slate-400 bg-slate-50 px-2 py-1 rounded">
                  {format(new Date(block.start_time), 'HH:mm')} - {format(new Date(block.end_time), 'HH:mm')}
                </span>
              </div>
              <p className="text-xs text-slate-500 uppercase tracking-wider font-bold">
                {block.type} BLOCK
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ScheduleTimeline;
