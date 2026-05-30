import { useTaskStatus, useDownloadFile } from '@/hooks/useConciliation';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { CheckCircle2, XCircle, Loader2, Download, AlertCircle } from 'lucide-react';

export function TaskTracker({ taskId, onReset }: { taskId: string; onReset: () => void }) {
  // Esse hook é aquele que faz o polling a cada 3 segundos!
  const { data, isLoading, isError } = useTaskStatus(taskId);
  const downloadMutation = useDownloadFile();

  const handleDownload = () => {
    downloadMutation.mutate(taskId);
  };

  // Se a API ainda não respondeu a primeira vez
  if (isLoading) {
    return (
      <Card className="border-slate-200 shadow-sm text-center py-12">
        <Loader2 className="w-10 h-10 animate-spin text-emerald-500 mx-auto mb-4" />
        <h3 className="text-lg font-medium text-slate-700">Conectando ao servidor...</h3>
      </Card>
    );
  }

  // Falha grave de conexão
  if (isError || !data) {
    return (
      <Card className="border-red-200 bg-red-50 shadow-sm text-center py-12">
        <AlertCircle className="w-10 h-10 text-red-500 mx-auto mb-4" />
        <h3 className="text-lg font-medium text-red-700 mb-4">Erro ao buscar status da tarefa</h3>
        <Button onClick={onReset} variant="outline" className="bg-white">Tentar Novamente</Button>
      </Card>
    );
  }

  // Lógica de exibição baseada no status que vem do Python
  const isCompleted = data.status === 'completed';
  const isFailed = data.status === 'failed';
  const isProcessing = data.status === 'processing' || data.status === 'pending';

  return (
    <Card className="border-slate-200 shadow-sm">
      <CardHeader className="text-center pb-2">
        <CardTitle className="text-2xl">Status do Processamento</CardTitle>
        <CardDescription>ID da Tarefa: {taskId}</CardDescription>
      </CardHeader>
      
      <CardContent className="space-y-8 pt-6">
        {/* Badges Visuais */}
        <div className="flex justify-center">
          {isProcessing && <Badge className="bg-blue-100 text-blue-700 hover:bg-blue-200 text-sm py-1 px-3"><Loader2 className="w-4 h-4 mr-2 animate-spin" /> Em Andamento</Badge>}
          {isCompleted && <Badge className="bg-emerald-100 text-emerald-700 hover:bg-emerald-200 text-sm py-1 px-3"><CheckCircle2 className="w-4 h-4 mr-2" /> Concluído com Sucesso</Badge>}
          {isFailed && <Badge className="bg-red-100 text-red-700 hover:bg-red-200 text-sm py-1 px-3"><XCircle className="w-4 h-4 mr-2" /> Falha no Processamento</Badge>}
        </div>

        {/* Barra de Progresso (Fica animada enquanto processa e enche no final) */}
        <div className="space-y-2">
          <Progress value={isCompleted ? 100 : isFailed ? 100 : 45} className={`h-3 ${isFailed ? 'bg-red-200' : ''}`} />
          <p className="text-sm text-center text-slate-500 font-medium">
            {isProcessing && 'A Inteligência Artificial está analisando as linhas...'}
            {isCompleted && 'Conciliação finalizada! O arquivo está pronto.'}
            {isFailed && (data.error || 'Ocorreu um erro ao processar os arquivos.')}
          </p>
        </div>

        {/* Botões Finais */}
        <div className="flex justify-center gap-4 pt-4 border-t border-slate-100">
          {isCompleted && (
            <Button 
              onClick={handleDownload} 
              disabled={downloadMutation.isPending}
              className="bg-emerald-600 hover:bg-emerald-700 text-white flex items-center gap-2"
            >
              {downloadMutation.isPending ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
              Baixar Planilha Resultante
            </Button>
          )}
          
          {(isCompleted || isFailed) && (
            <Button onClick={onReset} variant="outline">
              Fazer Nova Conciliação
            </Button>
          )}
        </div>
      </CardContent>
    </Card>
  );
}