import { useQuery } from '@tanstack/react-query';
import { statsService } from '@/services/api';

export function useDashboardStats() {
  return useQuery({
    queryKey: ['dashboardStats'],
    queryFn: statsService.getSummary,
    // Mantém os dados no cache "frescos" por 1 minuto para economizar requisições
    staleTime: 1000 * 60, 
  });
}