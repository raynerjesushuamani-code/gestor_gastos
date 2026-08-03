import { createContext, useContext, useMemo, useReducer, useState, createElement, useEffect } from "react"
import { applyDelta, ReflexEvent, hydrateClientStorage, useEventLoop, refs } from "$/utils/state"
import { jsx } from "@emotion/react";

export const initialState = {"reflex___state____state": {"is_hydrated_rx_state_": false, "router_rx_state_": {"session": {"client_token": "", "client_ip": "", "session_id": ""}, "headers": {"host": "", "origin": "", "upgrade": "", "connection": "", "cookie": "", "pragma": "", "cache_control": "", "user_agent": "", "sec_websocket_version": "", "sec_websocket_key": "", "sec_websocket_extensions": "", "accept_encoding": "", "accept_language": "", "raw_headers": {}}, "page": {"host": "", "path": "", "raw_path": "", "full_path": "", "full_raw_path": "", "params": {}}, "url": {"scheme": "", "netloc": "", "origin": "://", "path": "", "query": "", "query_parameters": {}, "fragment": "", "href": ""}, "route_id": ""}}, "reflex___state____state.gestor_gastos___states___login____login_state": {"anio_actual_rx_state_": 0, "blocked_until_rx_state_": 0.0, "email_rx_state_": "", "error_email_rx_state_": "", "error_general_rx_state_": "", "error_password_rx_state_": "", "fields_empty_rx_state_": true, "gastos_formatted_rx_state_": "S/ 0.00", "ingresos_formatted_rx_state_": "S/ 0.00", "is_authenticated_rx_state_": false, "is_blocked_rx_state_": false, "loading_rx_state_": false, "login_attempts_rx_state_": 0, "logout_message_rx_state_": "", "mes_actual_rx_state_": 0, "mes_label_rx_state_": "August 2026", "password_rx_state_": "", "saldo_rx_state_": 0.0, "saldo_formatted_rx_state_": "S/ 0.00", "session_start_time_rx_state_": 0.0, "show_logout_dialog_rx_state_": false, "show_password_rx_state_": false, "success_message_rx_state_": "", "total_gastos_rx_state_": 0.0, "total_ingresos_rx_state_": 0.0, "user_email_rx_state_": "", "user_id_rx_state_": 0}, "reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state": {"delete_cancel_message_rx_state_": "", "delete_error_rx_state_": "", "delete_loading_rx_state_": false, "delete_password_rx_state_": "", "delete_show_warning_rx_state_": false, "delete_success_rx_state_": "", "gracia_activa_rx_state_": false, "gracia_fecha_rx_state_": "", "show_delete_dialog_rx_state_": false}, "reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state": {"cantidad_categorias_rx_state_": 0, "categoria_activa_rx_state_": {}, "hay_gastos_rx_state_": false, "mostrar_movimientos_rx_state_": false, "movimientos_categoria_rx_state_": [], "pie_gradient_rx_state_": "conic-gradient(#E2E8F0 0% 100%)", "resumen_categorias_rx_state_": [], "total_gastos_categorias_rx_state_": 0.0}, "reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state": {"busqueda_rx_state_": "", "cargando_mas_rx_state_": false, "categoria_filtro_opciones_rx_state_": ["Todas"], "categoria_nombre_rx_state_": "", "categoria_opciones_rx_state_": [], "categorias_gasto_rx_state_": [], "concepto_rx_state_": "", "descripcion_rx_state_": "", "detalle_actual_rx_state_": {}, "editando_id_rx_state_": 0, "eliminar_actual_rx_state_": {}, "error_categoria_rx_state_": "", "error_concepto_rx_state_": "", "error_fecha_rx_state_": "", "error_monto_rx_state_": "", "es_recurrente_rx_state_": false, "fecha_rx_state_": "", "filtro_anio_rx_state_": 0, "filtro_categoria_rx_state_": "Todas", "filtro_desde_rx_state_": "", "filtro_hasta_rx_state_": "", "filtro_mes_rx_state_": 0, "filtro_tipo_rx_state_": "todos", "hay_movimientos_filtrados_rx_state_": false, "monto_rx_state_": "", "mostrar_confirmar_cancelar_rx_state_": false, "mostrar_confirmar_eliminar_rx_state_": false, "mostrar_detalle_rx_state_": false, "movimientos_filtrados_rx_state_": [], "movimientos_recientes_rx_state_": [], "orden_rx_state_": "Fecha (más reciente)", "saldo_filtrado_rx_state_": 0.0, "show_future_warning_rx_state_": false, "tiene_mas_filtrados_rx_state_": false, "tipo_rx_state_": "gasto", "total_gastos_filtrados_rx_state_": 0.0, "total_ingresos_filtrados_rx_state_": 0.0}, "reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state": {"confirm_password_rx_state_": "", "cooldown_seconds_rx_state_": 0, "cooldown_until_rx_state_": 0.0, "email_rx_state_": "", "error_confirm_rx_state_": "", "error_email_rx_state_": "", "error_general_rx_state_": "", "error_new_password_rx_state_": "", "fields_empty_rx_state_": true, "is_cooldown_rx_state_": false, "loading_rx_state_": false, "new_password_rx_state_": "", "reset_loading_rx_state_": false, "reset_success_rx_state_": false, "success_message_rx_state_": "", "token_rx_state_": "", "token_valido_rx_state_": false, "token_verificado_rx_state_": false}, "reflex___state____state.gestor_gastos___states___registro____registro_state": {"confirm_password_rx_state_": "", "email_rx_state_": "", "error_confirm_rx_state_": "", "error_email_rx_state_": "", "error_general_rx_state_": "", "error_password_rx_state_": "", "loading_rx_state_": false, "password_rx_state_": "", "success_message_rx_state_": ""}, "reflex___state____state.reflex___istate___shared____shared_state_base_internal": {}, "reflex___state____state.reflex___state____frontend_event_exception_state": {}, "reflex___state____state.reflex___state____on_load_internal_state": {}, "reflex___state____state.reflex___state____update_vars_internal_state": {}}

export const defaultColorMode = "system"
export const ColorModeContext = createContext({
  colorMode: defaultColorMode,
  resolvedColorMode: defaultColorMode === "dark" ? "dark" : "light",
  toggleColorMode: () => {},
  setColorMode: () => {},
});
export const UploadFilesContext = createContext(null);
export const DispatchContext = createContext(null);
export const StateContexts = {reflex___state____state: createContext(null),reflex___state____state__gestor_gastos___states___login____login_state: createContext(null),reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state: createContext(null),reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state: createContext(null),reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state: createContext(null),reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state: createContext(null),reflex___state____state__gestor_gastos___states___registro____registro_state: createContext(null),reflex___state____state__reflex___istate___shared____shared_state_base_internal: createContext(null),reflex___state____state__reflex___state____frontend_event_exception_state: createContext(null),reflex___state____state__reflex___state____on_load_internal_state: createContext(null),reflex___state____state__reflex___state____update_vars_internal_state: createContext(null),};
export const EventLoopContext = createContext(null);
export const clientStorage = {"cookies": {}, "local_storage": {}, "session_storage": {}}


export const state_name = "reflex___state____state"

export const exception_state_name = "reflex___state____state.reflex___state____frontend_event_exception_state"

// These events are triggered on initial load and each page navigation.
export const onLoadInternalEvent = () => {
    const internal_events = [];

    // Get tracked cookie and local storage vars to send to the backend.
    const client_storage_vars = hydrateClientStorage(clientStorage);
    // But only send the vars if any are actually set in the browser.
    if (client_storage_vars && Object.keys(client_storage_vars).length !== 0) {
        internal_events.push(
            ReflexEvent(
                'reflex___state____state.reflex___state____update_vars_internal_state.update_vars_internal',
                {vars: client_storage_vars},
            ),
        );
    }

    // `on_load_internal` triggers the correct on_load event(s) for the current page.
    // If the page does not define any on_load event, this will just set `is_hydrated = true`.
    internal_events.push(ReflexEvent('reflex___state____state.reflex___state____on_load_internal_state.on_load_internal'));

    return internal_events;
}

// The following events are sent when the websocket connects or reconnects.
export const initialEvents = () => [
    ReflexEvent('reflex___state____state.hydrate'),
    ...onLoadInternalEvent()
]
    

export const isDevMode = false;

// Module-level event dispatchers populated by ``EventLoopProvider`` on each
// render. Components reach addEvents/connectErrors via this import instead of
// hoisting ``useContext(EventLoopContext)`` so JSX literals (e.g.
// ``ErrorBoundary.onError``) constructed in any JS scope can dispatch events
// without depending on lexical hook hoisting.
let _addEventsImpl = (events, args, event_actions) => {
  console.warn("addEvents called before EventLoopProvider mounted", events);
};
let _connectErrorsImpl = [];

export function addEvents(events, args, event_actions) {
  return _addEventsImpl(events, args, event_actions);
}

export function getConnectErrors() {
  return _connectErrorsImpl;
}

export function UploadFilesProvider({ children }) {
  const [filesById, setFilesById] = useState({})
  refs["__clear_selected_files"] = (id) => setFilesById(filesById => {
    const newFilesById = {...filesById}
    delete newFilesById[id]
    return newFilesById
  })
  return createElement(
    UploadFilesContext.Provider,
    { value: [filesById, setFilesById] },
    children
  );
}

export function ClientSide(component) {
  return ({ children, ...props }) => {
    const [Component, setComponent] = useState(null);
    useEffect(() => {
      async function load() {
        const comp = await component();
        setComponent(() => comp);
      }
      load();
    }, []);
    return Component ? jsx(Component, props, children) : null;
  };
}

export function EventLoopProvider({ children }) {
  const dispatch = useContext(DispatchContext)
  const [addEventsLocal, connectErrors] = useEventLoop(
    dispatch,
    initialEvents,
    clientStorage,
  )
  // Populate the module-level dispatchers so JSX literals constructed
  // outside the React-tree path (e.g. ``ErrorBoundary.onError``) can call
  // ``addEvents`` without needing the events hook hoisted in their scope.
  _addEventsImpl = addEventsLocal;
  _connectErrorsImpl = connectErrors;
  return createElement(
    EventLoopContext.Provider,
    { value: [addEventsLocal, connectErrors] },
    children
  );
}

export function StateProvider({ children }) {
  const [reflex___state____state, dispatch_reflex___state____state] = useReducer(applyDelta, initialState["reflex___state____state"])
const [reflex___state____state__gestor_gastos___states___login____login_state, dispatch_reflex___state____state__gestor_gastos___states___login____login_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___login____login_state"])
const [reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state, dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state"])
const [reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state, dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state"])
const [reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state, dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state"])
const [reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state, dispatch_reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state"])
const [reflex___state____state__gestor_gastos___states___registro____registro_state, dispatch_reflex___state____state__gestor_gastos___states___registro____registro_state] = useReducer(applyDelta, initialState["reflex___state____state.gestor_gastos___states___registro____registro_state"])
const [reflex___state____state__reflex___istate___shared____shared_state_base_internal, dispatch_reflex___state____state__reflex___istate___shared____shared_state_base_internal] = useReducer(applyDelta, initialState["reflex___state____state.reflex___istate___shared____shared_state_base_internal"])
const [reflex___state____state__reflex___state____frontend_event_exception_state, dispatch_reflex___state____state__reflex___state____frontend_event_exception_state] = useReducer(applyDelta, initialState["reflex___state____state.reflex___state____frontend_event_exception_state"])
const [reflex___state____state__reflex___state____on_load_internal_state, dispatch_reflex___state____state__reflex___state____on_load_internal_state] = useReducer(applyDelta, initialState["reflex___state____state.reflex___state____on_load_internal_state"])
const [reflex___state____state__reflex___state____update_vars_internal_state, dispatch_reflex___state____state__reflex___state____update_vars_internal_state] = useReducer(applyDelta, initialState["reflex___state____state.reflex___state____update_vars_internal_state"])
  const dispatchers = useMemo(() => {
    return {
      "reflex___state____state": dispatch_reflex___state____state,
"reflex___state____state.gestor_gastos___states___login____login_state": dispatch_reflex___state____state__gestor_gastos___states___login____login_state,
"reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state": dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state,
"reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state": dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state,
"reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state": dispatch_reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state,
"reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state": dispatch_reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state,
"reflex___state____state.gestor_gastos___states___registro____registro_state": dispatch_reflex___state____state__gestor_gastos___states___registro____registro_state,
"reflex___state____state.reflex___istate___shared____shared_state_base_internal": dispatch_reflex___state____state__reflex___istate___shared____shared_state_base_internal,
"reflex___state____state.reflex___state____frontend_event_exception_state": dispatch_reflex___state____state__reflex___state____frontend_event_exception_state,
"reflex___state____state.reflex___state____on_load_internal_state": dispatch_reflex___state____state__reflex___state____on_load_internal_state,
"reflex___state____state.reflex___state____update_vars_internal_state": dispatch_reflex___state____state__reflex___state____update_vars_internal_state,
    }
  }, [])

  return (
    createElement(StateContexts.reflex___state____state,{value: reflex___state____state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state,{value: reflex___state____state__gestor_gastos___states___login____login_state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state,{value: reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state,{value: reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state,{value: reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state,{value: reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state},
createElement(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state,{value: reflex___state____state__gestor_gastos___states___registro____registro_state},
createElement(StateContexts.reflex___state____state__reflex___istate___shared____shared_state_base_internal,{value: reflex___state____state__reflex___istate___shared____shared_state_base_internal},
createElement(StateContexts.reflex___state____state__reflex___state____frontend_event_exception_state,{value: reflex___state____state__reflex___state____frontend_event_exception_state},
createElement(StateContexts.reflex___state____state__reflex___state____on_load_internal_state,{value: reflex___state____state__reflex___state____on_load_internal_state},
createElement(StateContexts.reflex___state____state__reflex___state____update_vars_internal_state,{value: reflex___state____state__reflex___state____update_vars_internal_state},
    createElement(DispatchContext, {value: dispatchers}, children)
    )))))))))))
  )
}