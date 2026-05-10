import React, { useState, useEffect } from 'react';
import axios from 'axios';
import TaskForm from './components/TaskForm';
import ScheduleTimeline from './components/ScheduleTimeline';
import AnalyticsDashboard from './components/AnalyticsDashboard';
import { Layout, CheckSquare, Trash2 } from 'lucide-react';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [tasks, setTasks] = useState([]);
  const [schedule, setSchedule] = useState([]);
  const [analytics, setAnalytics] = useState(null);

  const fetchData = async () => {
    try {
      const [tasksRes, scheduleRes, analyticsRes] = await Promise.all([
        axios.get(`${API_BASE_URL}/tasks/`),
        axios.get(`${API_BASE_URL}/schedule/`),
        axios.get(`${API_BASE_URL}/analytics/`)
      ]);
      setTasks(tasksRes.data);
      setSchedule(scheduleRes.data);
      setAnalytics(analyticsRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const addTask = async (task) => {
    try {
      await axios.post(`${API_BASE_URL}/tasks/`, task);
      fetchData();
    } catch (error) {
      console.error('Error adding task:', error);
    }
  };

  const toggleComplete = async (task) => {
    try {
      await axios.patch(`${API_BASE_URL}/tasks/${task.id}`, {
        completed: !task.completed
      });
      fetchData();
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  const deleteTask = async (taskId) => {
    try {
      await axios.delete(`${API_BASE_URL}/tasks/${taskId}`);
      fetchData();
    } catch (error) {
      console.error('Error deleting task:', error);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans">
      {/* Header */}
      <header className="bg-white border-b border-slate-200 sticky top-0 z-20">
        <div className="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-indigo-600 rounded-lg flex items-center justify-center">
              <div className="w-4 h-4 bg-white rounded-sm rotate-45" />
            </div>
            <h1 className="text-2xl font-black tracking-tight text-slate-900">BLOKK</h1>
          </div>
          <div className="text-sm font-medium text-slate-500">
            Intelligent Execution Assistant
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-6 py-8">
        {/* Analytics Section */}
        <section className="mb-10">
          <AnalyticsDashboard analytics={analytics} />
        </section>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-10">
          {/* Sidebar: Form and Tasks */}
          <div className="lg:col-span-1 space-y-8">
            <TaskForm onTaskAdded={addTask} />

            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
              <h2 className="text-xl font-bold mb-4 flex items-center gap-2 text-slate-800">
                <CheckSquare className="w-5 h-5 text-indigo-500" />
                Active Tasks
              </h2>
              <div className="space-y-3">
                {tasks.length === 0 && <p className="text-sm text-slate-400 italic">No tasks yet.</p>}
                {tasks.map(task => (
                  <div key={task.id} className="flex items-center justify-between p-3 rounded-lg bg-slate-50 border border-slate-100 group">
                    <div className="flex items-center gap-3">
                      <input
                        type="checkbox"
                        checked={task.completed}
                        onChange={() => toggleComplete(task)}
                        className="w-4 h-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-500"
                      />
                      <div>
                        <p className={`text-sm font-semibold ${task.completed ? 'line-through text-slate-400' : 'text-slate-700'}`}>
                          {task.title}
                        </p>
                        <p className="text-[10px] text-slate-500 uppercase tracking-wide font-bold">
                          {task.duration}m • {task.priority}
                        </p>
                      </div>
                    </div>
                    <button
                      onClick={() => deleteTask(task.id)}
                      className="text-slate-400 hover:text-rose-500 opacity-0 group-hover:opacity-100 transition-opacity"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Main: Timeline */}
          <div className="lg:col-span-2">
            <ScheduleTimeline schedule={schedule} />
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
