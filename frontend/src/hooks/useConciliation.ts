import { useMutation, useQuery } from '@tanstack/react-query';
import { conciliationService } from '@/services/api';

// Hook para enviar os arquivos
export function useUploadTask() {
  return useMutation({
    mutationFn: (data: { extrato: File; razao: File; apiKey?: string }) =>
      conciliationService.upload(data.extrato, data.razao, data.apiKey),
  });
}

// Hook para ficar checando o status (Polling)
export function useTaskStatus(taskId: string | null) {
  return useQuery({
    queryKey: ['taskStatus', taskId],
    queryFn: () => conciliationService.getStatus(taskId!),
    // Só ativa a consulta se o taskId existir
    enabled: !!taskId,
    // Refaz a requisição a cada 3 segundos, a menos que tenha terminado
    refetchInterval: (query) => {
      const status = query.state.data?.status;
      if (status === 'completed' || status === 'failed') {
        return false; // Para o polling
      }
      return 3000; // 3000ms = 3 segundos
    },
  });
}

// Hook extra para processar o download do arquivo invisivelmente
export function useDownloadFile() {
  return useMutation({
    mutationFn: (taskId: string) => conciliationService.download(taskId),
    onSuccess: (blob, taskId) => {
      // Cria um link temporário na memória do navegador e força o clique para baixar
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `resultado_conciliacao_${taskId.substring(0, 8)}.xlsx`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    },
  });
}