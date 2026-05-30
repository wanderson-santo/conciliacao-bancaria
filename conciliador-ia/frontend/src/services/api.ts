import axios from 'axios';

// Instância central do Axios
export const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  timeout: 15000, 
});

export interface UploadResponse {
  task_id: string;
  status: string;
  message: string;
}

export interface TaskStatusResponse {
  task_id: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  download_url?: string;
  error?: string;
}

export interface DashboardSummary {
  visao_geral: {
    total_arquivos_processados: number;
    processamentos_com_sucesso: number;
    taxa_sucesso_algoritmo: string;
  };
  volume_dados: {
    total_linhas_lidas: number;
    total_linhas_conciliadas: number;
    total_pendencias_extrato: number;
    total_pendencias_razao: number;
  };
}

export const conciliationService = {
  upload: async (extrato: File, razao: File, apiKey?: string) => {
    const formData = new FormData();
    formData.append('extrato', extrato);
    formData.append('razao', razao);
    if (apiKey) formData.append('api_key', apiKey);

    const response = await api.post<UploadResponse>('/api/v1/conciliation/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  getStatus: async (taskId: string) => {
    const response = await api.get<TaskStatusResponse>(`/api/v1/conciliation/status/${taskId}`);
    return response.data;
  },

  download: async (taskId: string) => {
    const response = await api.get(`/api/v1/conciliation/download/${taskId}`, {
      responseType: 'blob', 
    });
    return response.data as Blob;
  },
};

export const statsService = {
  getSummary: async () => {
    const response = await api.get<DashboardSummary>('/api/v1/stats/summary');
    return response.data;
  }
};