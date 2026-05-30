import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import type { ReactNode } from 'react'; // <-- Importação separada com 'type'
import { GeminiProvider } from './GeminiProvider';

// Inicializa o cliente que gerencia o cache das requisições
const queryClient = new QueryClient();

export function AppProviders({ children }: { children: ReactNode }) {
  return (
    <QueryClientProvider client={queryClient}>
      <GeminiProvider>
        {children}
      </GeminiProvider>
    </QueryClientProvider>
  );
}