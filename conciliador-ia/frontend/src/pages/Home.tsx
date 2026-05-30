import { useState } from 'react';
import { useForm, Controller } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';
import { UploadDropzone } from '@/components/UploadDropzone';
import { AIKeyInput } from '@/components/AIKeyInput';
import { TaskTracker } from '@/components/TaskTracker';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { useUploadTask } from '@/hooks/useConciliation';
import { Loader2 } from 'lucide-react';
import { toast } from 'sonner';

const schema = z.object({
  extrato: z.instanceof(File, { message: "O arquivo de extrato é obrigatório." }),
  razao: z.instanceof(File, { message: "O arquivo de razão é obrigatório." }),
  apiKey: z.string().optional(),
});

type FormData = z.infer<typeof schema>;

export function Home() {
  const [activeTaskId, setActiveTaskId] = useState<string | null>(null);
  
  // Trazemos o nosso hook de mutação
  const uploadTask = useUploadTask();

  const { control, handleSubmit, formState: { errors }, reset } = useForm<FormData>({
    resolver: zodResolver(schema),
    defaultValues: { apiKey: '' }
  });

  const onSubmit = (data: FormData) => {
    // Chama a API enviando os arquivos
    uploadTask.mutate(data, {
      onSuccess: (response) => {
        toast.success("Arquivos enviados com sucesso!");
        setActiveTaskId(response.task_id); // Isso vai esconder o form e mostrar o Rastreador
      },
      onError: () => {
        toast.error("Falha ao enviar arquivos para o servidor.");
      }
    });
  };

  const handleReset = () => {
    setActiveTaskId(null);
    reset(); // Limpa o formulário
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-800">Nova Conciliação</h1>
        <p className="text-slate-500 mt-2">Faça o upload dos seus arquivos para iniciar a análise inteligente.</p>
      </div>

      {/* RENDERIZAÇÃO CONDICIONAL: Se temos uma tarefa, mostra o Rastreador, senão, mostra o Formulário */}
      {activeTaskId ? (
        <TaskTracker taskId={activeTaskId} onReset={handleReset} />
      ) : (
        <Card className="border-slate-200 shadow-sm">
          <CardHeader>
            <CardTitle>Arquivos de Entrada</CardTitle>
            <CardDescription>Formatos suportados: .xlsx e .csv</CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <Controller
                  name="extrato"
                  control={control}
                  render={({ field }) => (
                    <UploadDropzone
                      label="1. Extrato Bancário"
                      file={field.value as File | null}
                      onChange={field.onChange}
                      error={errors.extrato?.message}
                    />
                  )}
                />
                
                <Controller
                  name="razao"
                  control={control}
                  render={({ field }) => (
                    <UploadDropzone
                      label="2. Razão Contábil"
                      file={field.value as File | null}
                      onChange={field.onChange}
                      error={errors.razao?.message}
                    />
                  )}
                />
              </div>

              <div className="border-t border-slate-100 pt-6">
                <Controller
                  name="apiKey"
                  control={control}
                  render={({ field }) => (
                    <AIKeyInput
                      value={field.value || ''}
                      onChange={field.onChange}
                      error={errors.apiKey?.message}
                    />
                  )}
                />
              </div>

              <div className="flex justify-end pt-4">
                <Button 
                  type="submit" 
                  disabled={uploadTask.isPending}
                  className="bg-emerald-600 hover:bg-emerald-700 text-white min-w-[200px]"
                >
                  {uploadTask.isPending ? (
                    <><Loader2 className="w-4 h-4 mr-2 animate-spin" /> Enviando...</>
                  ) : (
                    'Iniciar Processamento'
                  )}
                </Button>
              </div>
            </form>
          </CardContent>
        </Card>
      )}
    </div>
  );
}