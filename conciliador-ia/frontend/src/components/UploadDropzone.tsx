import { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { UploadCloud, FileSpreadsheet, X } from 'lucide-react';

type UploadDropzoneProps = {
  label: string;
  file: File | null;
  onChange: (file: File | null) => void;
  error?: string;
};

export function UploadDropzone({ label, file, onChange, error }: UploadDropzoneProps) {
  const onDrop = useCallback(
    (acceptedFiles: File[]) => {
      if (acceptedFiles.length > 0) {
        onChange(acceptedFiles[0]);
      }
    },
    [onChange]
  );

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'text/csv': ['.csv'],
    },
    maxFiles: 1,
  });

  return (
    <div className="w-full">
      <label className="block text-sm font-medium text-slate-700 mb-2">{label}</label>
      {!file ? (
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-lg p-6 flex flex-col items-center justify-center cursor-pointer transition-colors ${
            isDragActive ? 'border-emerald-500 bg-emerald-50/50' : 'border-slate-300 hover:border-emerald-400 hover:bg-slate-50'
          } ${error ? 'border-red-500 bg-red-50' : ''}`}
        >
          <input {...getInputProps()} />
          <UploadCloud className={`w-10 h-10 mb-3 ${isDragActive ? 'text-emerald-500' : 'text-slate-400'}`} />
          <p className="text-sm text-slate-600 text-center">
            <span className="font-semibold text-emerald-600">Clique para selecionar</span> ou arraste
          </p>
          <p className="text-xs text-slate-500 mt-1">Apenas .xlsx ou .csv</p>
        </div>
      ) : (
        <div className="border border-slate-200 rounded-lg p-4 flex items-center justify-between bg-white shadow-sm">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-emerald-100 text-emerald-600 rounded-md">
              <FileSpreadsheet className="w-6 h-6" />
            </div>
            <div className="overflow-hidden">
              <p className="text-sm font-medium text-slate-700 truncate max-w-[150px]">{file.name}</p>
              <p className="text-xs text-slate-500">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
            </div>
          </div>
          <button
            type="button"
            onClick={(e) => { e.stopPropagation(); onChange(null); }}
            className="p-1.5 text-slate-400 hover:text-red-500 hover:bg-red-50 rounded-md transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      )}
      {error && <p className="text-sm text-red-500 mt-1">{error}</p>}
    </div>
  );
}