import { useDashboardStats } from '@/hooks/useDashboard';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { 
  Loader2, AlertCircle, FileSpreadsheet, CheckCircle2, 
  Percent, Database, ListChecks, AlertTriangle 
} from 'lucide-react';

export function Dashboard() {
  const { data, isLoading, isError } = useDashboardStats();

  // Tela de Carregamento
  if (isLoading) {
    return (
      <div className="p-8 h-screen flex flex-col items-center justify-center text-slate-500">
        <Loader2 className="w-10 h-10 animate-spin text-emerald-500 mb-4" />
        <p className="text-lg">Carregando métricas de conciliação...</p>
      </div>
    );
  }

  // Tela de Erro de Conexão
  if (isError || !data) {
    return (
      <div className="p-8 h-screen flex flex-col items-center justify-center text-red-500">
        <AlertCircle className="w-12 h-12 mb-4" />
        <h2 className="text-xl font-bold mb-2">Ops! Falha na conexão.</h2>
        <p className="text-slate-600">Não foi possível buscar as estatísticas. Verifique se o servidor backend está rodando.</p>
      </div>
    );
  }

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Dashboard de BI</h1>
        <p className="text-slate-500 mt-2">Visão geral da assertividade e volumetria de dados processados.</p>
      </div>

      {/* Sessão 1: Visão Geral */}
      <h2 className="text-xl font-semibold text-slate-700 border-b pb-2 mt-8">Visão Geral do Sistema</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Total de Processamentos</CardTitle>
            <FileSpreadsheet className="w-5 h-5 text-blue-500" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-800">{data.visao_geral.total_arquivos_processados}</div>
            <p className="text-xs text-slate-500 mt-1">Arquivos analisados até hoje</p>
          </CardContent>
        </Card>

        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Conciliações com Sucesso</CardTitle>
            <CheckCircle2 className="w-5 h-5 text-emerald-500" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-800">{data.visao_geral.processamentos_com_sucesso}</div>
            <p className="text-xs text-slate-500 mt-1">Finalizados sem erros no robô</p>
          </CardContent>
        </Card>

        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Taxa de Sucesso</CardTitle>
            <Percent className="w-5 h-5 text-purple-500" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-slate-800">{data.visao_geral.taxa_sucesso_algoritmo}</div>
            <p className="text-xs text-slate-500 mt-1">Assertividade do algoritmo</p>
          </CardContent>
        </Card>
      </div>

      {/* Sessão 2: Volumetria de Dados */}
      <h2 className="text-xl font-semibold text-slate-700 border-b pb-2 mt-12">Volumetria de Linhas</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Linhas Lidas</CardTitle>
            <Database className="w-4 h-4 text-slate-400" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">{data.volume_dados.total_linhas_lidas}</div>
          </CardContent>
        </Card>

        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Linhas Conciliadas</CardTitle>
            <ListChecks className="w-4 h-4 text-emerald-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">{data.volume_dados.total_linhas_conciliadas}</div>
          </CardContent>
        </Card>

        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Pendências (Extrato)</CardTitle>
            <AlertTriangle className="w-4 h-4 text-amber-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">{data.volume_dados.total_pendencias_extrato}</div>
          </CardContent>
        </Card>

        <Card className="border-slate-200 shadow-sm">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Pendências (Razão)</CardTitle>
            <AlertTriangle className="w-4 h-4 text-rose-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">{data.volume_dados.total_pendencias_razao}</div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}