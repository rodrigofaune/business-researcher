import { Button } from "@/components/ui/button";
import { InputForm } from "@/components/InputForm";

interface WelcomeScreenProps {
  handleSubmit: (query: string) => void;
  isLoading: boolean;
  onCancel: () => void;
}

export function WelcomeScreen({
  handleSubmit,
  isLoading,
  onCancel,
}: WelcomeScreenProps) {
  const sampleQueries = [
    "Analizar estrategia digital de BCI vs Santander Chile",
    "Investigar impacto de nuevas regulaciones fintech de la CMF", 
    "Comparar tasas hipotecarias entre los 5 principales bancos chilenos",
    "Estudiar transformación digital del Banco Estado"
  ];

  return (
    <div className="flex-1 flex flex-col items-center justify-center p-4 overflow-hidden">
      <div className="w-full max-w-2xl mx-auto space-y-8">
        
        {/* Logo and Title */}
        <div className="text-center space-y-6">
          <img 
            src="https://ci3.googleusercontent.com/meips/ADKq_NbL7NrEqQAbAV8JDhLOPsr-GpiuimHnuX7S9RpcrwIl24pi-v847xpbbtIg9vPnOTW_Pswg7IesHzHoGmpZmY_CspmXz_Hsr1zxOaj9DGZnQb0j0FzSUUdWas_WNMf4wnjmJMVsths=s0-d-e1-ft#https://imgsslscl.masterbase.com/v1/bancointernmktcl/b/cuotas/logo-banco-azul.png" 
            alt="Banco Internacional" 
            className="h-8 object-contain mx-auto"
          />
          <div className="space-y-3">
            <h1 className="text-2xl font-medium text-foreground">
              ¿En qué puedo ayudarte?
            </h1>
            <p className="text-muted-foreground text-sm max-w-md mx-auto">
              Plataforma de Inteligencia Bancaria Chilena
            </p>
          </div>
        </div>

        {/* Sample Queries */}
        <div className="space-y-3">
          {sampleQueries.map((query, index) => (
            <button
              key={index}
              onClick={() => handleSubmit(query)}
              className="w-full text-left p-3 rounded-xl border border-border hover:border-primary/50 
                         bg-card hover:bg-accent/50 transition-all duration-200 group"
              disabled={isLoading}
            >
              <span className="text-sm text-muted-foreground group-hover:text-foreground">
                {query}
              </span>
            </button>
          ))}
        </div>
        
        {/* Input Form */}
        <div className="space-y-4">
          <InputForm onSubmit={handleSubmit} isLoading={isLoading} context="banking-research" />
          
          {isLoading && (
            <div className="flex justify-center">
              <Button
                variant="outline"
                onClick={onCancel}
                className="text-destructive hover:text-destructive border-destructive/50"
              >
                Cancelar
              </Button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}