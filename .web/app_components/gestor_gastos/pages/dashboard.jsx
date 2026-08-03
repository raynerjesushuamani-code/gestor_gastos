
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isTrue} from "$/utils/state"
import {Button as RadixThemesButton,Flex as RadixThemesFlex,Text as RadixThemesText} from "@radix-ui/themes"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"








export const Flex_flex_cb518691fd64e78fd4938dfda2e9bb92_4022b7bb = memo(({children}) => {
    const on_click_80c4c334c52fb057cd2da2cae0ccb4cb = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.ir_a_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_80c4c334c52fb057cd2da2cae0ccb4cb},children)
    )
});

export const Flex_flex_ddf2c091db51c3058bda985f5eb02581_4022b7bb = memo(({children}) => {
    const on_click_9c5bcbedf1bec74b65353c1a5cfd0076 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_categorias", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_9c5bcbedf1bec74b65353c1a5cfd0076},children)
    )
});

export const Flex_flex_4439bb39ae971ee5439d0e32276b4c1f_4022b7bb = memo(({children}) => {
    const on_click_24d1810d608bb1268d8c7418d5c35ce6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___ajustes____ajustes_state.ir_a_ajustes", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_24d1810d608bb1268d8c7418d5c35ce6},children)
    )
});

export const Flex_flex_40fa7c38860f2a9fd49ba0ddc6a351df_4022b7bb = memo(({children}) => {
    const on_click_0dd0723a11d249be997873c1efbe67a6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.toggle_logout_dialog", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["color"] : "#DC2626", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262608" }), ["width"] : "100%" }),direction:"row",onClick:on_click_0dd0723a11d249be997873c1efbe67a6},children)
    )
});

export const Button_button_bcd3e6a870ee42db1680303e6168c130_4022b7bb = memo(({children}) => {
    const on_click_871f8da7be8a9f3710f2b64b84ed2b32 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.cancel_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_871f8da7be8a9f3710f2b64b84ed2b32},children)
    )
});

export const Button_button_5028f33d777bf8333078792f7260a251_4022b7bb = memo(({children}) => {
    const on_click_d1f1f87d91517233c6999617da6ba69d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.confirm_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_d1f1f87d91517233c6999617da6ba69d},children)
    )
});

export const Cond_comp_8a48e116bf1d01965f0688e4e504289c_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.show_logout_dialog_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_d19aee1af82d85bea97b70099ed9304b_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.logout_message_rx_state_
    )
});

export const Cond_comp_54fa3192a33dd9c4616e1568944479d2_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.logout_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_98f0b7a669037f12d79e7406ad4dba1f_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        ("Bienvenido/a, "+reflex___state____state__gestor_gastos___states___login____login_state.user_email_rx_state_)
    )
});

export const Button_button_4cd106cbaf4eca94ed55fe44f70246d2_4022b7bb = memo(({children}) => {
    const on_click_a8e390ff8e0c3c9dcb54885646102a17 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.mes_anterior", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Mes anterior",css:({ ["width"] : "36px", ["height"] : "36px", ["fontSize"] : "14px", ["borderRadius"] : "8px", ["background"] : "#FFFFFF", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_a8e390ff8e0c3c9dcb54885646102a17},children)
    )
});

export const Bare_comp_48c85a4143dfe7de295f2cf16a5cdb5c_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.mes_label_rx_state_
    )
});

export const Button_button_abf86cefcace5a76b7edba0f51ab36bb_4022b7bb = memo(({children}) => {
    const on_click_ad7e1074b29234599619d3f62c587843 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.mes_siguiente", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Mes siguiente",css:({ ["width"] : "36px", ["height"] : "36px", ["fontSize"] : "14px", ["borderRadius"] : "8px", ["background"] : "#FFFFFF", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_ad7e1074b29234599619d3f62c587843},children)
    )
});

export const Bare_comp_2016859da5c11fecd84c008495fcaac5_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.ingresos_formatted_rx_state_
    )
});

export const Bare_comp_fe9670079f3db08ad7b8c258063c9238_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.gastos_formatted_rx_state_
    )
});

export const Bare_comp_09832aa102029dd2a85ef9a558263c3c_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.saldo_formatted_rx_state_
    )
});

export const Text_text_f3ed992cb4735a22d0a17036400e493a_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "28px", ["fontWeight"] : "700", ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state.saldo_rx_state_ >= 0) ? "#059669" : "#DC2626") })},children)
    )
});

export const Button_button_f0eb09a1f32c19705a26d3a9e4e39143_4022b7bb = memo(({children}) => {
    const on_click_67b354449bc51feee617f75625c94e68 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["width"] : "200px", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_67b354449bc51feee617f75625c94e68},children)
    )
});

export const Cond_comp_3fd346653c142083749c9c59dc47d1df_4022b7bb = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.is_authenticated_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});
