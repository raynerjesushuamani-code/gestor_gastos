
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue} from "$/utils/state"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import {Button as RadixThemesButton,Text as RadixThemesText,TextField as RadixThemesTextField} from "@radix-ui/themes"
import DebounceInput from "react-debounce-input"








export const Bare_comp_1dba8412fe99035a7cd2bd85d885f969_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        reflex___state____state__gestor_gastos___states___registro____registro_state.error_general_rx_state_
    )
});

export const Text_text_cc580e1bcdc2714e85fe7dc61189e0fa_1d7a92a8 = memo(({children}) => {
    const on_click_93c36e41e4927182df6ec421007de808 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "600", ["textDecoration"] : "underline", ["cursor"] : "pointer" }),onClick:on_click_93c36e41e4927182df6ec421007de808},children)
    )
});

export const Cond_comp_5a57fb1d604181dd010a2d84f16f48e6_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (reflex___state____state__gestor_gastos___states___registro____registro_state.error_general_rx_state_.includes("ya est\u00e1 registrado")?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Text_text_2d749c12e1996418a77d35837f88fc26_1d7a92a8 = memo(({children}) => {
    const on_click_cc33d8fc55f61ec33cf7f3650277b051 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.reintentar", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "600", ["textDecoration"] : "underline", ["cursor"] : "pointer" }),onClick:on_click_cc33d8fc55f61ec33cf7f3650277b051},children)
    )
});

export const Cond_comp_e32524d5d553ef2e926cad11217450c1_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (reflex___state____state__gestor_gastos___states___registro____registro_state.error_general_rx_state_.includes("Error de conexi\u00f3n")?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_9189013fe1958573b1a9d3c2be41a7df_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_general_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_2da321d60199a12831e54bd674eda77d_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        reflex___state____state__gestor_gastos___states___registro____registro_state.success_message_rx_state_
    )
});

export const Cond_comp_85a0c798ee2d490e5c7454ea670ae227_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___registro____registro_state.success_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_dc49c9b7e306b84635be0cf816c13987_1d7a92a8 = memo(({children}) => {
    const on_change_73fec6d860a7c107c739caf602688504 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.set_email", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        jsx(DebounceInput,{"aria-label":"Correo electr\u00f3nico",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_73fec6d860a7c107c739caf602688504,placeholder:"tu@correo.com",type:"email",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___registro____registro_state.email_rx_state_) ? reflex___state____state__gestor_gastos___states___registro____registro_state.email_rx_state_ : "")},)
    )
});

export const Bare_comp_a833153eeb2a731c15e7167223bf14b3_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        reflex___state____state__gestor_gastos___states___registro____registro_state.error_email_rx_state_
    )
});

export const Cond_comp_9598bb78c63ea61ccda48a86885dcf17_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_8917507a80f1fed02007548dbe4c80ff_1d7a92a8 = memo(({children}) => {
    const on_change_4b8d83dbdd7ff448762b85abb3d410ae = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.set_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        jsx(DebounceInput,{"aria-label":"Contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_password_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_4b8d83dbdd7ff448762b85abb3d410ae,placeholder:"\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",type:"password",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___registro____registro_state.password_rx_state_) ? reflex___state____state__gestor_gastos___states___registro____registro_state.password_rx_state_ : "")},)
    )
});

export const Bare_comp_a7c6b25a96e037f985c3c216e0f5874a_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        reflex___state____state__gestor_gastos___states___registro____registro_state.error_password_rx_state_
    )
});

export const Cond_comp_2d1871b0dfa0f7de59cce4cd6bb117a6_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_password_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_9e23d9754ee4bff098f46791c385f595_1d7a92a8 = memo(({children}) => {
    const on_change_6cb916cb3a6bdedc96c79c83f99d5147 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.set_confirm_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        jsx(DebounceInput,{"aria-label":"Confirmar contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_confirm_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_6cb916cb3a6bdedc96c79c83f99d5147,placeholder:"\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",type:"password",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___registro____registro_state.confirm_password_rx_state_) ? reflex___state____state__gestor_gastos___states___registro____registro_state.confirm_password_rx_state_ : "")},)
    )
});

export const Bare_comp_f2c6500336f7cdeb9a501c693dc4c525_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        reflex___state____state__gestor_gastos___states___registro____registro_state.error_confirm_rx_state_
    )
});

export const Cond_comp_c0567c8302ab7d3af91309318f170f59_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___registro____registro_state.error_confirm_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_886c70a215a8fa95d1738f62385b0f37_1d7a92a8 = memo(({children}) => {
    const on_click_7d68249865768a2b0e47c645a16f0f1d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.handle_register", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Registrarse",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_7d68249865768a2b0e47c645a16f0f1d},children)
    )
});

export const Cond_comp_d735dbcb8906e912468b62c0993c9407_1d7a92a8 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___registro____registro_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___registro____registro_state)



    return(
        (reflex___state____state__gestor_gastos___states___registro____registro_state.loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Text_text_dcadb028ed3e795162289753fb39f618_1d7a92a8 = memo(({children}) => {
    const on_click_93c36e41e4927182df6ec421007de808 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___registro____registro_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Ir a inicio de sesi\u00f3n",as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "600", ["textDecoration"] : "underline", ["cursor"] : "pointer" }),onClick:on_click_93c36e41e4927182df6ec421007de808},children)
    )
});
