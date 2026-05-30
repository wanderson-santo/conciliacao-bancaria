import { Outlet } from 'react-router-dom';
import { Sidebar } from '../components/Sidebar';
import { Toaster } from '@/components/ui/sonner'; // Importe isto

export function AppLayout() {
  return (
    <div className="min-h-screen bg-slate-50 flex">
      <Sidebar />
      {/* O main possui uma margem à esquerda (ml-64) igual à largura da Sidebar fixa */}
      <main className="flex-1 ml-64 min-h-screen">
        <Outlet /> 
      </main>
      <Toaster position="top-right" richColors /> {/* Adicione isto */}
    </div>
  );
}