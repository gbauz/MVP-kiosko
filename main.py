import  kiosco,Ipry, validacion_qr, intercomunicador, apertura, bienvenida, monitoreo, alerta_seguridad, bitacora

def flujo_ingreso():
    placa = Ipry.detectar_placa()
    visitante = Ipry.verificar_placa(placa)
    if not visitante:
        visitante = kiosco.registrar_visitante()
    autorizado = validacion_qr.validar_qr(visitante) or intercomunicador.autorizar_manual(visitante)
    if autorizado:
        apertura.abrir_puerta()
        bienvenida.enviar_mensaje(visitante)
        bitacora.registrar_ingreso(visitante)
        monitoreo.iniciar_trazabilidad(visitante)
    if alerta_seguridad.detectar_desvio(visitante):
        alerta_seguridad.generar_alerta(visitante)
        bitacora.registrar_salida(visitante)

if __name__ == "__main__":
    flujo_ingreso()
