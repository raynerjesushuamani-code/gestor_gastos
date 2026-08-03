
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue} from "$/utils/state"
import {Box as RadixThemesBox,Button as RadixThemesButton,TextField as RadixThemesTextField} from "@radix-ui/themes"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import DebounceInput from "react-debounce-input"








export const Button_button_71407e07da48144a5ea7ea983e3f9d93_05218206 = memo(({children}) => {
    const on_click_8fc869c4f7de2fbb653a4038e49cfd89 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Ir a iniciar sesi\u00f3n",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }), ["mt"] : "8px" }),onClick:on_click_8fc869c4f7de2fbb653a4038e49cfd89},children)
    )
});

export const Bare_comp_76d5c41320726d7c0e4cd34250afbd44_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_general_rx_state_
    )
});

export const Cond_comp_5f135dd6022e3b3645bca5695b4809e9_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_general_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_4df85eb1631ed5e2ad1530f3e092b1c0_05218206 = memo(({children}) => {
    const on_change_30ed5808ddbf63eea10ebf328f7179ae = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.set_new_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        jsx(DebounceInput,{"aria-label":"Nueva contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_new_password_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_30ed5808ddbf63eea10ebf328f7179ae,placeholder:"\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",type:"password",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.new_password_rx_state_) ? reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.new_password_rx_state_ : "")},)
    )
});

export const Bare_comp_df1b6f02037a86631133da4fd3dbc6bf_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_new_password_rx_state_
    )
});

export const Cond_comp_da868bbc1c2de96a4ff9557ae063fa02_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_new_password_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_fed25565240ef635c205137b34617159_05218206 = memo(({children}) => {
    const on_change_e110a129207dcb2863bb055a3d3ea932 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.set_confirm_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        jsx(DebounceInput,{"aria-label":"Confirmar contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_confirm_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_e110a129207dcb2863bb055a3d3ea932,placeholder:"\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",type:"password",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.confirm_password_rx_state_) ? reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.confirm_password_rx_state_ : "")},)
    )
});

export const Bare_comp_11099d148cf6844ab60038f634c76db8_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_confirm_rx_state_
    )
});

export const Cond_comp_7ca9a7287b91f0a47e0cb4ce784d35ec_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_confirm_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_218689442724a17c8ca78c955cd9827a_05218206 = memo(({children}) => {
    const on_click_e0dcb822622c4b5e32f886988fb68bfa = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.handle_restablecer_contrasena", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Guardar nueva contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_e0dcb822622c4b5e32f886988fb68bfa},children)
    )
});

export const Cond_comp_a089fae475e3ae3fe162a4c8c9823c30_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.reset_loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_2b9b7ccd0edb6035fcbfa66deadd4b65_05218206 = memo(({children}) => {
    const on_click_a7c09784c6eb689713635ea25ef78cc6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.ir_a_recuperar", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Solicitar nuevo enlace de recuperaci\u00f3n",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }), ["mt"] : "8px" }),onClick:on_click_a7c09784c6eb689713635ea25ef78cc6},children)
    )
});

export const Cond_comp_1f533ff86675d68fb16c4781939224d3_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.token_valido_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_6b2a762a93d7156bd3e1e56cf8a39dd5_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!(reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.token_verificado_rx_state_)?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_9250797154b997b20aca8746a5c1dac4_05218206 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.reset_success_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Box_box_b2f21896e9c61dc2863cd3c2f6a6a90d_05218206 = memo(({children}) => {
    
                useEffect(() => {
                    ((...args) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.verificar_token", ({ ["token"] : (isTrue(reflex___state____state.router_rx_state_?.["url"]?.["query_parameters"]?.["token"]) ? reflex___state____state.router_rx_state_?.["url"]?.["query_parameters"]?.["token"] : "") }), ({  })))], args, ({  }))))()
                    return () => {
                        
                    }
                }, []);
const reflex___state____state = useContext(StateContexts.reflex___state____state)



    return(
        jsx(RadixThemesBox,{css:({ ["width"] : "100%" })},children)
    )
});
