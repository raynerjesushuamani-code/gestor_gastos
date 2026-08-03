
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue,pyAnd} from "$/utils/state"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import DebounceInput from "react-debounce-input"
import {Button as RadixThemesButton,Text as RadixThemesText,TextField as RadixThemesTextField} from "@radix-ui/themes"








export const Bare_comp_8320dcdce1b54961f33010b93b81cac3_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.error_general_rx_state_
    )
});

export const Cond_comp_b0f66be3feee2d331317bc943739a470_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.error_general_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_1f42d3cbd88a83a4d8364a826e260d16_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.success_message_rx_state_
    )
});

export const Bare_comp_d19aee1af82d85bea97b70099ed9304b_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.logout_message_rx_state_
    )
});

export const Cond_comp_54fa3192a33dd9c4616e1568944479d2_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.logout_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_f6ed672bfb3fb0b2369b164a862418c2_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.success_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_547659692aa46519b8755457be442fcd_23bcbe79 = memo(({children}) => {
    const on_change_3b41b907d33e5ed462329ebf8bc3bc1e = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.set_email", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        jsx(DebounceInput,{"aria-label":"Correo electr\u00f3nico",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : ((!((reflex___state____state__gestor_gastos___states___login____login_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? true : (pyAnd(true, () => ((reflex___state____state__gestor_gastos___states___login____login_state.email_rx_state_?.valueOf?.() === ""?.valueOf?.()))) ? true : false)) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_3b41b907d33e5ed462329ebf8bc3bc1e,placeholder:"tu@correo.com",type:"email",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state.email_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state.email_rx_state_ : "")},)
    )
});

export const Bare_comp_9a4b9af75e631e1bb1192710905b51f7_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.error_email_rx_state_
    )
});

export const Cond_comp_46f11d1234e82446acbaea846fc4ee99_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.error_email_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_aa3d674c3fec419d71c4404caf148b02_23bcbe79 = memo(({children}) => {
    const on_change_debc282f815f9437bf89f5f675f5e266 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.set_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        jsx(DebounceInput,{"aria-label":"Contrase\u00f1a",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 48px 0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : ((!((reflex___state____state__gestor_gastos___states___login____login_state.error_password_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? true : ((reflex___state____state__gestor_gastos___states___login____login_state.password_rx_state_?.valueOf?.() === ""?.valueOf?.()) ? true : false)) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["&:focus"] : ({ ["borderColor"] : "#2563EB", ["boxShadow"] : "0 0 0 3px #2563EB20" }) }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_debc282f815f9437bf89f5f675f5e266,placeholder:"\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",type:(reflex___state____state__gestor_gastos___states___login____login_state.show_password_rx_state_ ? "text" : "password"),value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state.password_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state.password_rx_state_ : "")},)
    )
});

export const Bare_comp_ac7f93cb8925731933bbfbe388f8f8b7_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.show_password_rx_state_ ? "Ocultar" : "Mostrar")
    )
});

export const Text_text_79150472b6ab060b8469deab63a9f74f_23bcbe79 = memo(({children}) => {
    const on_click_f3ab7c57a340f90e2e1e9987762d0d35 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.toggle_show_password", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Mostrar u ocultar contrase\u00f1a",as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "13px", ["fontWeight"] : "600", ["cursor"] : "pointer", ["position"] : "absolute", ["right"] : "16px", ["top"] : "38px", ["&:hover"] : ({ ["opacity"] : 0.8 }) }),onClick:on_click_f3ab7c57a340f90e2e1e9987762d0d35},children)
    )
});

export const Button_button_e385a07631ff5bf04604ad6d3527c9d7_23bcbe79 = memo(({children}) => {
    const on_click_1acf8e652cf83bc1305ade813b1915f5 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.handle_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Iniciar sesi\u00f3n",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_1acf8e652cf83bc1305ade813b1915f5},children)
    )
});

export const Cond_comp_f080ec5d1588e8f97378ddbfc4fb06b8_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.fields_empty_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_4a9cc141735556e68e132a9c175d0095_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.is_blocked_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_19f54069fc3ce396c0669ba36f9605f5_23bcbe79 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Text_text_07b450232e7b0cbd4d10c296918ece93_23bcbe79 = memo(({children}) => {
    const on_click_a5236e9642e7106047f34900375a7d3e = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.olvide_contrasena", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Recuperar contrase\u00f1a",as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "500", ["textAlign"] : "center", ["cursor"] : "pointer", ["mt"] : "12px", ["&:hover"] : ({ ["opacity"] : 0.8 }) }),onClick:on_click_a5236e9642e7106047f34900375a7d3e},children)
    )
});

export const Text_text_bcb3aaba49ef1e7d571a64246e1a11d7_23bcbe79 = memo(({children}) => {
    const on_click_5396aabf989f83ae78bc193c90f001de = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.ir_al_registro", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Ir a registro",as:"p",css:({ ["color"] : "#2563EB", ["fontSize"] : "14px", ["fontWeight"] : "600", ["textDecoration"] : "underline", ["cursor"] : "pointer" }),onClick:on_click_5396aabf989f83ae78bc193c90f001de},children)
    )
});
