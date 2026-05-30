import { NavLink } from 'react-router-dom';
import { LayoutDashboard, FileSpreadsheet } from 'lucide-react';

export function Sidebar() {
  return (
    <aside className="w-64 bg-slate-900 text-slate-300 flex flex-col h-screen fixed left-0 top-0">
      <div className="p-6 border-b border-slate-800">
        <h2 className="text-xl font-bold text-emerald-400 flex items-center gap-2">
          <FileSpreadsheet className="w-6 h-6" />
          ConciliaBot
        </h2>
      </div>

      <nav className="flex-1 p-4 space-y-2">
        <NavLink
          to="/"
          className={({ isActive }) =>
            `flex items-center gap-3 px-4 py-3 rounded-md transition-colors ${
              isActive ? 'bg-emerald-500/10 text-emerald-400' : 'hover:bg-slate-800 hover:text-white'
            }`
          }
        >
          <FileSpreadsheet className="w-5 h-5" />
          Nova Conciliação
        </NavLink>

        <NavLink
          to="/dashboard"
          className={({ isActive }) =>
            `flex items-center gap-3 px-4 py-3 rounded-md transition-colors ${
              isActive ? 'bg-emerald-500/10 text-emerald-400' : 'hover:bg-slate-800 hover:text-white'
            }`
          }
        >
          <LayoutDashboard className="w-5 h-5" />
          Dashboard BI
        </NavLink>
      </nav>
    </aside>
  );
}