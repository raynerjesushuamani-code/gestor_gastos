
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue} from "$/utils/state"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import DebounceInput from "react-debounce-input"
import {Button as RadixThemesButton,Text as RadixThemesText,TextField as RadixThemesTextField} from "@radix-ui/themes"








export const Bare_comp_76d5c41320726d7c0e4cd34250afbd44_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_general_rx_state_
    )
});

export const Cond_comp_5f135dd6022e3b3645bca5695b4809e9_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_general_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_696e9d6337d1e11cb717c8864b10b159_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.success_message_rx_state_
    )
});

export const Cond_comp_b4c53de0b23eef6869de4b37be96b80e_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.success_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_7e110e7273e5c3a4fd812de40316c277_d64171da = memo(({children}) => {
    const on_change_0b3aeaddbbc6ae77501833795fc9c1c4 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.set_email", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        jsx(DebounceInput,{"aria-label":"Correo electr\u00f3nico",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_0b3aeaddbbc6ae77501833795fc9c1c4,placeholder:"tu@correo.com",type:"email",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.email_rx_state_) ? reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.email_rx_state_ : "")},)
    )
});

export const Bare_comp_e66ed364d54c0633de039f67897c38ad_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_email_rx_state_
    )
});

export const Cond_comp_a62402513f9cd90805d2c6a6ebf0690b_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_d4a1cf1242e1faab388f0407003976a0_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.cooldown_seconds_rx_state_
    )
});

export const Button_button_90c8eea03f7f638c2f2fb8cddf54cf0d_d64171da = memo(({children}) => {
    const on_click_152b6f658934e53bdecae0d5b3b70a2c = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.handle_solicitar_recuperacion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Enviar enlace de recuperaci\u00f3n",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_152b6f658934e53bdecae0d5b3b70a2c},children)
    )
});

export const Cond_comp_840805086ec43dd98bd7e570ea0b2fe7_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.is_cooldown_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_ae9f5b50b54faf814944b2a85a3cf4b8_d64171da = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state)



    return(
        (reflex___state____state__gestor_gastos___states___recuperacion____recuperacion_state.loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Text_text_06a3770d26090cd60ea0e11ed9a7a06e_d64171da = memo(({children}) => {
    const on_click_8fc869c4f7de2fbb653a4038e49cfd89 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___recuperacion____recuperacion_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Volver al inicio de sesi\u00f3n",as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "600", ["textAlign"] : "center", ["cursor"] : "pointer", ["mt"] : "16px", ["&:hover"] : ({ ["opacity"] : 0.8 }) }),onClick:on_click_8fc869c4f7de2fbb653a4038e49cfd89},children)
    )
});
