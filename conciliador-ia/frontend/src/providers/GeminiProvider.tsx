import { createContext, useContext, useState } from 'react';
import type { ReactNode } from 'react'; // <-- Importação separada com 'type'

type GeminiContextType = {
  apiKey: string | null;
  setApiKey: (key: string | null) => void;
};

const GeminiContext = createContext<GeminiContextType | undefined>(undefined);

export function GeminiProvider({ children }: { children: ReactNode }) {
  const [apiKey, setApiKey] = useState<string | null>(null);

  return (
    <GeminiContext.Provider value={{ apiKey, setApiKey }}>
      {children}
    </GeminiContext.Provider>
  );
}

// Silencia o aviso do Vite apenas para a exportação deste Hook
// eslint-disable-next-line react-refresh/only-export-components
export const useGemini = () => {
  const context = useContext(GeminiContext);
  if (context === undefined) {
    throw new Error('useGemini deve ser usado dentro de um GeminiProvider');
  }
  return context;
};