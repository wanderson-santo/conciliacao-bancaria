import { KeyRound } from 'lucide-react';
import { Input } from '@/components/ui/input';
type AIKeyInputProps = {
  value: string;
  onChange: (val: string) => void;
  error?: string;
};

export function AIKeyInput({ value, onChange, error }: AIKeyInputProps) {
  return (
    <div className="w-full">
      <label className="block text-sm font-medium text-slate-700 mb-2">
        Chave API do Google Gemini (Opcional)
      </label>
      <div className="relative">
        <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
          <KeyRound className="h-5 w-5 text-slate-400" />
        </div>
        <Input
          type="password"
          placeholder="Insira sua API Key..."
          className={`pl-10 ${error ? 'border-red-500 focus-visible:ring-red-500' : ''}`}
          value={value}
          onChange={(e) => onChange(e.target.value)}
        />
      </div>
      {error && <p className="text-sm text-red-500 mt-1">{error}</p>}
      <p className="text-xs text-slate-500 mt-1">
        Sua chave é mantida apenas no navegador e não é salva no servidor.
      </p>
    </div>
  );
}