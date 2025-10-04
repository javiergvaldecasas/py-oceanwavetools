function [ Eth] = FuncionTransferencia( FrecInput,h, tipo )
%FuncionTransferencia devuelve los valores de la funci�n de transferencia
%teorica para una pala piston
%   Frec es un vector (fila) con las frecuencias de c�lculo
%   h la profundidad del agua en la pala.



% Dos procedimientos.
%1     
%     calcula el valor de la función de transferencia
%     para todos los puntos.
%2 
%     Calcula el valor de la función de transferencia para algunos puntos y
%     para el resto se hace una extrapolación lineal


if tipo==1
    Frec=FrecInput;
else
    Frec=linspace(min(FrecInput),max(FrecInput),30);
end


syms k
for i=1:length(Frec)

    %Resolver ecuaci�n de la dispersi�n para obtener k
    
%S(i)=double(abs(solve(((2*pi()*Frec(i))^2)==(9.81*k*tanh(k*h)))));
x0 = [1];
opts = optimset('Diagnostics','off', 'Display','off');
[S(i),fval] = fsolve(@(k)EcuacionDispersion(k,h,Frec(i)),x0,opts);
N=0.5+((S(i)*h)/(sinh(2*S(i)*h)));

%Valor de la funcion de transferencia
Eth1(i)=tanh(S(i)*h)/N;

end


% Extrapolar los valores restantes

Eth=interp1(Frec,Eth1,FrecInput);
end