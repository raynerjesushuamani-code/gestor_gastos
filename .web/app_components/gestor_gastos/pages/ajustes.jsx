
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue,pyAnd} from "$/utils/state"
import {Button as RadixThemesButton,Flex as RadixThemesFlex,TextField as RadixThemesTextField} from "@radix-ui/themes"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import DebounceInput from "react-debounce-input"








export const Flex_flex_da15dbef900890b5dd3ebd545ccc9065_2e7d02cb = memo(({children}) => {
    const on_click_c0455f9189fbde7d87521dc897e98ba9 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.ir_al_dashboard", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_c0455f9189fbde7d87521dc897e98ba9},children)
    )
});

export const Flex_flex_cb518691fd64e78fd4938dfda2e9bb92_2e7d02cb = memo(({children}) => {
    const on_click_80c4c334c52fb057cd2da2cae0ccb4cb = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.ir_a_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_80c4c334c52fb057cd2da2cae0ccb4cb},children)
    )
});

export const Flex_flex_ddf2c091db51c3058bda985f5eb02581_2e7d02cb = memo(({children}) => {
    const on_click_9c5bcbedf1bec74b65353c1a5cfd0076 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_categorias", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_9c5bcbedf1bec74b65353c1a5cfd0076},children)
    )
});

export const Flex_flex_40fa7c38860f2a9fd49ba0ddc6a351df_2e7d02cb = memo(({children}) => {
    const on_click_0dd0723a11d249be997873c1efbe67a6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.toggle_logout_dialog", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["color"] : "#DC2626", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262608" }), ["width"] : "100%" }),direction:"row",onClick:on_click_0dd0723a11d249be997873c1efbe67a6},children)
    )
});

export const Button_button_bcd3e6a870ee42db1680303e6168c130_2e7d02cb = memo(({children}) => {
    const on_click_871f8da7be8a9f3710f2b64b84ed2b32 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.cancel_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_871f8da7be8a9f3710f2b64b84ed2b32},children)
    )
});

export const Button_button_5028f33d777bf8333078792f7260a251_2e7d02cb = memo(({children}) => {
    const on_click_d1f1f87d91517233c6999617da6ba69d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.confirm_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_d1f1f87d91517233c6999617da6ba69d},children)
    )
});

export const Cond_comp_8a48e116bf1d01965f0688e4e504289c_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.show_logout_dialog_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_ad20f3513d61b5901bf13175b43ade7b_2e7d02cb = memo(({children}) => {
    const on_change_4f01080e8bf754888d54fd968aa86c95 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.set_delete_password", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        jsx(DebounceInput,{"aria-label":"Contrase\u00f1a para eliminar cuenta",css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_error_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_4f01080e8bf754888d54fd968aa86c95,placeholder:"Ingresa tu contrase\u00f1a para confirmar",type:"password",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_password_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_password_rx_state_ : "")},)
    )
});

export const Bare_comp_e821ec647669300ac1e04297194cc72c_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_error_rx_state_
    )
});

export const Cond_comp_a1181fd0c24613f8e181f1be8440747d_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_error_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_e5464c9cdfb8f3691f33f80aa69ea31a_2e7d02cb = memo(({children}) => {
    const on_click_77e99f95b50e59fd84f409b5318a9810 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.hide_delete_dialog", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_77e99f95b50e59fd84f409b5318a9810},children)
    )
});

export const Button_button_44b7fbb439c009c758f402db8ac33f7c_2e7d02cb = memo(({children}) => {
    const on_click_c98eaf721abcefd5610340e93a26de08 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.confirm_deletion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar eliminaci\u00f3n de cuenta",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_c98eaf721abcefd5610340e93a26de08},children)
    )
});

export const Cond_comp_69ad50bf3cee076ededec780f059677f_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_eac4bc7b295f60a768a7988dd33d97d6_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        (pyAnd(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.show_delete_dialog_rx_state_, () => (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_show_warning_rx_state_))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_f0df47130ff5ef79b758b4e6762ee71f_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_success_rx_state_
    )
});

export const Cond_comp_a3f1dbe122122b985b1499dff49ea0f7_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_success_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_22022f75a0096f91b48f6ac28c1b136b_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_cancel_message_rx_state_
    )
});

export const Cond_comp_a9892cdc12690eefea2ba7f4e0a3d8e2_2e7d02cb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___ajustes____ajustes_state.delete_cancel_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_d5467fdc503ae94c8a0ab2cdf2eb50ef_2e7d02cb = memo(({children}) => {
    const on_click_83ac6827aaef7a391f443dffc90dca09 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.show_warning", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Solicitar eliminaci\u00f3n de cuenta",css:({ ["height"] : "40px", ["fontSize"] : "13px", ["fontWeight"] : "600", ["borderRadius"] : "8px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["padding"] : "0 20px", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_83ac6827aaef7a391f443dffc90dca09},children)
    )
});
