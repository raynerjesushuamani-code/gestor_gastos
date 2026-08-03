
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isNotNullOrUndefined,isTrue} from "$/utils/state"
import {Box as RadixThemesBox,Button as RadixThemesButton,Checkbox as RadixThemesCheckbox,Flex as RadixThemesFlex,Select as RadixThemesSelect,Text as RadixThemesText,TextArea as RadixThemesTextArea,TextField as RadixThemesTextField} from "@radix-ui/themes"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"
import DebounceInput from "react-debounce-input"








export const Flex_flex_05c45a0cb2e3381f7f00e676b21d68f0_c5625cf3 = memo(({children}) => {
    const on_click_7c9594110934e6f5623a20d71be2653f = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.ir_al_dashboard", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_7c9594110934e6f5623a20d71be2653f},children)
    )
});

export const Flex_flex_ddf2c091db51c3058bda985f5eb02581_c5625cf3 = memo(({children}) => {
    const on_click_9c5bcbedf1bec74b65353c1a5cfd0076 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_categorias", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_9c5bcbedf1bec74b65353c1a5cfd0076},children)
    )
});

export const Flex_flex_3dcd2900af71412ab59cc921e92f66a8_c5625cf3 = memo(({children}) => {
    const on_click_c2aa3058a6f40bc54097189661692350 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.ir_a_ajustes", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_c2aa3058a6f40bc54097189661692350},children)
    )
});

export const Flex_flex_40fa7c38860f2a9fd49ba0ddc6a351df_c5625cf3 = memo(({children}) => {
    const on_click_0dd0723a11d249be997873c1efbe67a6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.toggle_logout_dialog", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["color"] : "#DC2626", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262608" }), ["width"] : "100%" }),direction:"row",onClick:on_click_0dd0723a11d249be997873c1efbe67a6},children)
    )
});

export const Button_button_bcd3e6a870ee42db1680303e6168c130_c5625cf3 = memo(({children}) => {
    const on_click_871f8da7be8a9f3710f2b64b84ed2b32 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.cancel_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_871f8da7be8a9f3710f2b64b84ed2b32},children)
    )
});

export const Button_button_5028f33d777bf8333078792f7260a251_c5625cf3 = memo(({children}) => {
    const on_click_d1f1f87d91517233c6999617da6ba69d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.confirm_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_d1f1f87d91517233c6999617da6ba69d},children)
    )
});

export const Cond_comp_8a48e116bf1d01965f0688e4e504289c_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.show_logout_dialog_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Text_text_3156eb39d288a01b16d7b263bf41818e_c5625cf3 = memo(({children}) => {
    const on_click_f28579ac270d06c9fac7d2bd17439607 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cerrar_detalle", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Cerrar detalle",as:"p",css:({ ["fontSize"] : "18px", ["color"] : "#64748B", ["cursor"] : "pointer" }),onClick:on_click_f28579ac270d06c9fac7d2bd17439607},children)
    )
});

export const Bare_comp_8ada0c7cef7615e208b992b6e2499d42_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["categoria_icono"]
    )
});

export const Bare_comp_ac812ee7758e556e9113a22f6f83e00b_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "Gasto" : "Ingreso")
    )
});

export const Text_text_4fe0a6e2117db52af2b07596d4867479_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "16px", ["fontWeight"] : "700", ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#059669") })},children)
    )
});

export const Bare_comp_a3af4022af353f8dc750144ae4488663_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? ("-S/ "+reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["monto"]) : ("+S/ "+reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["monto"]))
    )
});

export const Text_text_9b4c4fceeed773e80a1ccee837d757b2_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "18px", ["fontWeight"] : "700", ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#059669") })},children)
    )
});

export const Bare_comp_f8b24e317f3d6b72416458ef878ffd90_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["fecha"]
    )
});

export const Bare_comp_6fb3e708a4d9fd01f5b0d00f6e1c8cd6_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["categoria_nombre"]?.valueOf?.() === ""?.valueOf?.())) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["categoria_nombre"] : "Sin categor\u00eda")
    )
});

export const Cond_comp_b788f45ce1ae745ba1b3d6906edb53cf_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.())?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_107adbb38a5f8083d8bf1a3088361c74_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["concepto"]?.valueOf?.() === ""?.valueOf?.())) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["concepto"] : "\u2014")
    )
});

export const Cond_comp_50658d8d32a5c867a413158b7b588705_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (isTrue(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["es_recurrente"])?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_abea7b22a94f8761bca336d3c6bde149_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)
const on_click_95ce765575a54e4771f6738a44f3b393 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.pedir_eliminacion", ({ ["mov_id"] : reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.detalle_actual_rx_state_?.["id"] }), ({ ["stopPropagation"] : true })))], [_e], ({  })))), [addEvents, ReflexEvent, reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state])



    return(
        jsx(RadixThemesButton,{"aria-label":"Eliminar movimiento",css:({ ["width"] : "100%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#DC2626", ["border"] : "1px solid #DC2626", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262610" }), ["mt"] : "8px" }),onClick:on_click_95ce765575a54e4771f6738a44f3b393},children)
    )
});

export const Cond_comp_3375b69ab15768e387d1a93d04015571_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.mostrar_detalle_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_22872cbe7c54c972cd021e520b38d833_c5625cf3 = memo(({children}) => {
    const on_click_86e1499ccab6025b3f5428060478872e = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cancelar_confirmacion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Seguir editando",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_86e1499ccab6025b3f5428060478872e},children)
    )
});

export const Button_button_19740734b7a2d9025fcabd66b2bf1078_c5625cf3 = memo(({children}) => {
    const on_click_f71d89e43f2f21c84d4ad07581ffcd66 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cancelar_edicion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Descartar cambios",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_f71d89e43f2f21c84d4ad07581ffcd66},children)
    )
});

export const Cond_comp_22b72f8c013030abb5e66138ea325070_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.mostrar_confirmar_cancelar_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_aa7e013d8d3d938a885febc4cad52c41_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "Gasto" : "Ingreso")
    )
});

export const Text_text_cbff7a085004b7744075f9ded4876cf8_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "13px", ["fontWeight"] : "700", ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#059669") })},children)
    )
});

export const Bare_comp_5e4e1dbde1b7c135d288f7596181a898_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? ("-S/ "+reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["monto"]) : ("+S/ "+reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["monto"]))
    )
});

export const Bare_comp_34b3f748206e4c651c211d55822bea53_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ("\u2022 "+reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["fecha"])
    )
});

export const Bare_comp_d988c63f884472ea2c24536d1ebdcfbc_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["concepto"]?.valueOf?.() === ""?.valueOf?.())) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.eliminar_actual_rx_state_?.["concepto"] : "\u2014")
    )
});

export const Button_button_85bcf41cf01f14959fc1702a4f1bbb04_c5625cf3 = memo(({children}) => {
    const on_click_c57889f0c1daa0f71c2491da45fd5413 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cancelar_eliminacion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar eliminaci\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_c57889f0c1daa0f71c2491da45fd5413},children)
    )
});

export const Button_button_751724becb617ec24a19c256f018b39f_c5625cf3 = memo(({children}) => {
    const on_click_351dc78923b7f60a7bb474fdca7eaaa3 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.confirmar_eliminacion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar eliminaci\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_351dc78923b7f60a7bb474fdca7eaaa3},children)
    )
});

export const Cond_comp_19f54069fc3ce396c0669ba36f9605f5_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.loading_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_d079e3b215c2c04e46c43c57205c1169_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.mostrar_confirmar_eliminar_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_d83c80d19cb9cdd434bc649930be135e_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.editando_id_rx_state_?.valueOf?.() !== 0?.valueOf?.()) ? "Editar movimiento" : "Nuevo movimiento")
    )
});

export const Text_text_54788c7baa4cf4269e4168f8f3562919_c5625cf3 = memo(({children}) => {
    const on_click_f71d89e43f2f21c84d4ad07581ffcd66 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cancelar_edicion", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Salir de edici\u00f3n",as:"p",css:({ ["fontSize"] : "16px", ["color"] : "#64748B", ["cursor"] : "pointer" }),onClick:on_click_f71d89e43f2f21c84d4ad07581ffcd66},children)
    )
});

export const Cond_comp_d4b2c486ed299dc886483acebe47181c_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.editando_id_rx_state_?.valueOf?.() !== 0?.valueOf?.())?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_a3cb67b827fb61da1fe8370a38e5c641_c5625cf3 = memo(({children}) => {
    const on_click_5833dd170a9087cef45557b402cbfaeb = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_tipo", ({ ["value"] : "gasto" }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["flex"] : "1", ["borderRadius"] : "8px 0 0 8px", ["background"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#F8FAFC"), ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "white" : "#1E293B"), ["border"] : ("1px solid "+((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#E2E8F0")), ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_5833dd170a9087cef45557b402cbfaeb},children)
    )
});

export const Button_button_066f291c1c1f2746c7a376e11d311104_c5625cf3 = memo(({children}) => {
    const on_click_db4150b0d38c4a6b556648b99a68d0d7 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_tipo", ({ ["value"] : "ingreso" }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["flex"] : "1", ["borderRadius"] : "0 8px 8px 0", ["background"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "#059669" : "#F8FAFC"), ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "white" : "#1E293B"), ["border"] : ("1px solid "+((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "#059669" : "#E2E8F0")), ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_db4150b0d38c4a6b556648b99a68d0d7},children)
    )
});

export const Bare_comp_1f42d3cbd88a83a4d8364a826e260d16_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.success_message_rx_state_
    )
});

export const Cond_comp_f6ed672bfb3fb0b2369b164a862418c2_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state.success_message_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_26ec0eee33cc034a800d8706f4c18203_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.show_future_warning_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_6f3185bb92cdb63f5ef79aa9583d744f_c5625cf3 = memo(({children}) => {
    const on_change_3ea0d71d65512be13a733fc8f968fd30 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_monto", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_monto_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextField.Root,inputMode:"decimal",onChange:on_change_3ea0d71d65512be13a733fc8f968fd30,placeholder:"0.00",type:"text",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.monto_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.monto_rx_state_ : "")},)
    )
});

export const Bare_comp_3781a8f3eb40e699ed2af80bd5880cb5_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_monto_rx_state_
    )
});

export const Cond_comp_2869c51a890df089f0584dd294f8149d_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_monto_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Foreach_comp_82e32e493aff7615887a16a2b67521b0_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        Array.prototype.map.call(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.categoria_opciones_rx_state_ ?? [],((item_rx_state_,index_d6d6157c99650830f12a866606ea87b7)=>(jsx(RadixThemesSelect.Item,{key:index_d6d6157c99650830f12a866606ea87b7,value:item_rx_state_},item_rx_state_))))
    )
});

export const Selectroot_select__root_85dbdef6106fce113d43ffb69a282000_c5625cf3 = memo(({children}) => {
    const on_change_892e172500e0e6962acd0e22f764a28e = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_categoria_nombre", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesSelect.Root,{css:({ ["height"] : "48px", ["fontSize"] : "14px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_categoria_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),onValueChange:on_change_892e172500e0e6962acd0e22f764a28e,value:reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.categoria_nombre_rx_state_},children)
    )
});

export const Bare_comp_83f49012d4d468f1566b3061822cb02a_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_categoria_rx_state_
    )
});

export const Cond_comp_7d4155cfacb6bdce0175644c75cf8707_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_categoria_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_7da8e7acf761482d2076c936e1791b63_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.())?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_be00d9d2575f7ea14cf50c31ee88cfa4_c5625cf3 = memo(({children}) => {
    const on_change_c474a91a55eb8f6f7196e251a753bc9e = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_concepto", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_concepto_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_c474a91a55eb8f6f7196e251a753bc9e,placeholder:"Ej: Sueldo Mayo",type:"text",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.concepto_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.concepto_rx_state_ : "")},)
    )
});

export const Bare_comp_b3256629766904b96c28448e00b68a7c_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_concepto_rx_state_
    )
});

export const Cond_comp_fadb6fb50d8414091b302d03ed0b2420_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_concepto_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_caca73359679050ac9e7a5dbe14bb42a_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.())?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_c272ac093b2b2619004292e081cfd1d3_c5625cf3 = memo(({children}) => {
    const on_change_6a7664b820594e67cbc8b722e8e9ac8d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_fecha", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["width"] : "100%", ["height"] : "48px", ["fontSize"] : "16px", ["padding"] : "0 16px", ["border"] : "1.5px solid #E2E8F0", ["borderColor"] : (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_fecha_rx_state_?.valueOf?.() === ""?.valueOf?.())) ? "#DC2626" : "#E2E8F0"), ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_6a7664b820594e67cbc8b722e8e9ac8d,type:"date",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.fecha_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.fecha_rx_state_ : "")},)
    )
});

export const Bare_comp_1068b00632e53d29559972ae3609ade7_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_fecha_rx_state_
    )
});

export const Cond_comp_ebc479e9a63185ba5292c51e1bc4c434_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (!((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.error_fecha_rx_state_?.valueOf?.() === ""?.valueOf?.()))?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Debounceinput_debounceinput_de36440e52b17b4850ecbf156c95552f_c5625cf3 = memo(({children}) => {
    const on_change_b7763f4c3e976c9c291660c5c767d348 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_descripcion", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["width"] : "100%", ["minHeight"] : "80px", ["fontSize"] : "14px", ["padding"] : "12px 16px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextArea,onChange:on_change_b7763f4c3e976c9c291660c5c767d348,placeholder:"Opcional, m\u00e1ximo 300 caracteres",resize:"vertical",value:reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.descripcion_rx_state_},)
    )
});

export const Checkbox_checkbox_b260ee97f944127c8f8a3076775ef276_c5625cf3 = memo(({children}) => {
    const on_change_9616d713010383aef7e953e29e90632a = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_es_recurrente", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesCheckbox,{checked:reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.es_recurrente_rx_state_,onCheckedChange:on_change_9616d713010383aef7e953e29e90632a,size:"2"},)
    )
});

export const Button_button_1c5827e39a0868f73ae0c195626c8eab_c5625cf3 = memo(({children}) => {
    const on_click_cb318b4eaaed2ece28fe984db346b009 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.pedir_confirmacion_cancelar", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar",css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["flex"] : "1", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_cb318b4eaaed2ece28fe984db346b009},children)
    )
});

export const Button_button_5031b452476ccbedb3bd6317183cf1fa_c5625cf3 = memo(({children}) => {
    const on_click_bc3b7223fc955a4786aa4746cebb0238 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.actualizar", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Actualizar movimiento",css:({ ["flex"] : "1", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_bc3b7223fc955a4786aa4746cebb0238},children)
    )
});

export const Button_button_3fc487c3a3a37eda16b32d135c59006c_c5625cf3 = memo(({children}) => {
    const on_click_f25832b17c19380bdd8129a15bad67f1 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.registrar", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Guardar movimiento",css:({ ["flex"] : "1", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_f25832b17c19380bdd8129a15bad67f1},children)
    )
});

export const Selectroot_select__root_5be333ca0eff46de79d8b3d2a6ec6e17_c5625cf3 = memo(({children}) => {
    const on_change_6105db2b22fdf2da591c194f1f11f23b = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_mes", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesSelect.Root,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),onValueChange:on_change_6105db2b22fdf2da591c194f1f11f23b,value:((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_mes_rx_state_?.valueOf?.() === 0?.valueOf?.()) ? "Todos los meses" : ["", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]?.at?.(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_mes_rx_state_))},children)
    )
});

export const Selectroot_select__root_746140642f0f2e3f9a819c4d62eda66b_c5625cf3 = memo(({children}) => {
    const on_change_13ebb5aa1a143cd8aa2a324eb81d7a77 = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_anio", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesSelect.Root,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),onValueChange:on_change_13ebb5aa1a143cd8aa2a324eb81d7a77,value:((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_anio_rx_state_?.valueOf?.() === 0?.valueOf?.()) ? "Todos los a\u00f1os" : "reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_anio_rx_state_")},children)
    )
});

export const Button_button_95c2bcc53f827b39e7ac1dc5b3ee0934_c5625cf3 = memo(({children}) => {
    const on_click_68aa1423a2cfd104cb46b37fe1a886ea = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_tipo", ({ ["value"] : "todos" }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["fontWeight"] : "600", ["borderRadius"] : "8px", ["background"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "todos"?.valueOf?.()) ? "#2563EB" : "#F8FAFC"), ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "todos"?.valueOf?.()) ? "white" : "#1E293B"), ["border"] : ("1px solid "+((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "todos"?.valueOf?.()) ? "#2563EB" : "#E2E8F0")), ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_68aa1423a2cfd104cb46b37fe1a886ea},children)
    )
});

export const Button_button_c4a9ef233a7e34bdc9119e23ee65bac6_c5625cf3 = memo(({children}) => {
    const on_click_7be5750486d8f8dce73a6dfb4802dfcd = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_tipo", ({ ["value"] : "gasto" }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["fontWeight"] : "600", ["borderRadius"] : "8px", ["background"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "#2563EB" : "#F8FAFC"), ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "white" : "#1E293B"), ["border"] : ("1px solid "+((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "gasto"?.valueOf?.()) ? "#2563EB" : "#E2E8F0")), ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_7be5750486d8f8dce73a6dfb4802dfcd},children)
    )
});

export const Button_button_12f5c2df08d367999770bfeef494c96d_c5625cf3 = memo(({children}) => {
    const on_click_1a5bd607798a87cfd6722dced293115f = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_tipo", ({ ["value"] : "ingreso" }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["fontWeight"] : "600", ["borderRadius"] : "8px", ["background"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "#2563EB" : "#F8FAFC"), ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "white" : "#1E293B"), ["border"] : ("1px solid "+((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_tipo_rx_state_?.valueOf?.() === "ingreso"?.valueOf?.()) ? "#2563EB" : "#E2E8F0")), ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_1a5bd607798a87cfd6722dced293115f},children)
    )
});

export const Foreach_comp_a519b2187aadd1d2f26ff2742927285f_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        Array.prototype.map.call(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.categoria_filtro_opciones_rx_state_ ?? [],((item_rx_state_,index_d6d6157c99650830f12a866606ea87b7)=>(jsx(RadixThemesSelect.Item,{key:index_d6d6157c99650830f12a866606ea87b7,value:item_rx_state_},item_rx_state_))))
    )
});

export const Selectroot_select__root_2f798dfe5fc77083928647feb7f547b0_c5625cf3 = memo(({children}) => {
    const on_change_5ab34c13e7e9796505505a8aea90b6ad = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_categoria", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesSelect.Root,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),onValueChange:on_change_5ab34c13e7e9796505505a8aea90b6ad,value:reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_categoria_rx_state_},children)
    )
});

export const Selectroot_select__root_df87099e09dcc29a816953d8753568b2_c5625cf3 = memo(({children}) => {
    const on_change_e5267296692dd29f528cd448a2093d6c = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_orden", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesSelect.Root,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),onValueChange:on_change_e5267296692dd29f528cd448a2093d6c,value:reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.orden_rx_state_},children)
    )
});

export const Debounceinput_debounceinput_018e1eb872531103707f4bf423acf0f4_c5625cf3 = memo(({children}) => {
    const on_change_0ef32379ea6a1262df467301773dc23f = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_busqueda", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["flex"] : "2", ["minWidth"] : "200px", ["height"] : "44px", ["fontSize"] : "14px", ["padding"] : "0 14px", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_0ef32379ea6a1262df467301773dc23f,placeholder:"\ud83d\udd0d Buscar por descripci\u00f3n o categor\u00eda",type:"text",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.busqueda_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.busqueda_rx_state_ : "")},)
    )
});

export const Debounceinput_debounceinput_c7462ee695798e586a861fbd1a41c183_c5625cf3 = memo(({children}) => {
    const on_change_c3a059575aa7b308899ad1beb8bf2a95 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_desde", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["width"] : "100%", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["padding"] : "0 10px" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_c3a059575aa7b308899ad1beb8bf2a95,type:"date",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_desde_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_desde_rx_state_ : "")},)
    )
});

export const Debounceinput_debounceinput_5d77c01a110f9d714068becaf2eae0c1_c5625cf3 = memo(({children}) => {
    const on_change_62e1adff97553ed699be8e2ba125fa19 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.set_filtro_hasta", ({ ["value"] : _e?.["target"]?.["value"] }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])
const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(DebounceInput,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["width"] : "100%", ["border"] : "1.5px solid #E2E8F0", ["borderRadius"] : "10px", ["background"] : "#F1F5F9", ["color"] : "#1E293B", ["outline"] : "none", ["padding"] : "0 10px" }),debounceTimeout:300,element:RadixThemesTextField.Root,onChange:on_change_62e1adff97553ed699be8e2ba125fa19,type:"date",value:(isNotNullOrUndefined(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_hasta_rx_state_) ? reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.filtro_hasta_rx_state_ : "")},)
    )
});

export const Button_button_7131cd01ffa3d7a1f6f993d50ce6d3b5_c5625cf3 = memo(({children}) => {
    const on_click_eac7eba352c57e44a8e94d5259501321 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.reset_filtros", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "13px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }), ["alignSelf"] : "flex-end" }),onClick:on_click_eac7eba352c57e44a8e94d5259501321},children)
    )
});

export const Bare_comp_46ce167451680c25929f361918d4297e_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ("+S/ "+(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.total_ingresos_filtrados_rx_state_.toLocaleString('en-US', ((decimals) => ({minimumFractionDigits: decimals, maximumFractionDigits: decimals}))(2)).replaceAll(',', ",")))
    )
});

export const Bare_comp_0e80982b8b5c361f8492bbb70238f716_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ("-S/ "+(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.total_gastos_filtrados_rx_state_.toLocaleString('en-US', ((decimals) => ({minimumFractionDigits: decimals, maximumFractionDigits: decimals}))(2)).replaceAll(',', ",")))
    )
});

export const Bare_comp_0f7c482bd45c3aedbae1e2a3c1e646ea_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.saldo_filtrado_rx_state_ >= 0) ? ("+S/ "+(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.saldo_filtrado_rx_state_.toLocaleString('en-US', ((decimals) => ({minimumFractionDigits: decimals, maximumFractionDigits: decimals}))(2)).replaceAll(',', ","))) : ("-S/ "+(Math.abs(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.saldo_filtrado_rx_state_).toLocaleString('en-US', ((decimals) => ({minimumFractionDigits: decimals, maximumFractionDigits: decimals}))(2)).replaceAll(',', ","))))
    )
});

export const Text_text_1da6fe0603f49e51284e2743e0e893fe_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "20px", ["fontWeight"] : "700", ["color"] : ((reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.saldo_filtrado_rx_state_ >= 0) ? "#059669" : "#DC2626") })},children)
    )
});

export const Foreach_comp_3ee93ccd165cd0857f72ce0f8e3ef80e_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        Array.prototype.map.call(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.movimientos_filtrados_rx_state_ ?? [],((m_rx_state_,index_a11d272e345ae0206655af59b2295c9b)=>(jsx(RadixThemesBox,{css:({ ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB04" }) }),key:index_a11d272e345ae0206655af59b2295c9b,onClick:((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.abrir_detalle", ({ ["mov_id"] : m_rx_state_?.["id"] }), ({  })))], [_e], ({  }))))},jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "14px 0", ["borderBottom"] : "1px solid #E2E8F0" }),direction:"row"},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "18px" })},((m_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? m_rx_state_?.["categoria_icono"] : "\ud83d\udfe2")),jsx(RadixThemesBox,{css:({ ["flex"] : "1" })},jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "2" }),direction:"row"},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "14px", ["fontWeight"] : "500", ["color"] : "#1E293B" })},((m_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? m_rx_state_?.["categoria_nombre"] : m_rx_state_?.["concepto"])),jsx(Fragment,{},(isTrue(m_rx_state_?.["es_recurrente"])?(jsx(Fragment,{},jsx(RadixThemesText,{"aria-label":"Recurrente",as:"p",css:({ ["fontSize"] : "13px" })},"\ud83d\udd01"))):(jsx(Fragment,{},))))),jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "12px", ["color"] : "#64748B" })},m_rx_state_?.["fecha"])),jsx(RadixThemesBox,{"aria-label":"Editar movimiento",css:({ ["padding"] : "6px", ["borderRadius"] : "8px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB10" }) }),onClick:((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.abrir_edicion", ({ ["mov_id"] : m_rx_state_?.["id"] }), ({ ["stopPropagation"] : true })))], [_e], ({  }))))},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "15px" })},"\u270f\ufe0f")),jsx(RadixThemesBox,{"aria-label":"Eliminar movimiento",css:({ ["padding"] : "6px", ["borderRadius"] : "8px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262610" }) }),onClick:((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.pedir_eliminacion", ({ ["mov_id"] : m_rx_state_?.["id"] }), ({ ["stopPropagation"] : true })))], [_e], ({  }))))},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "15px" })},"\ud83d\uddd1\ufe0f")),jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "15px", ["fontWeight"] : "600", ["color"] : ((m_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? "#DC2626" : "#059669") })},((m_rx_state_?.["tipo"]?.valueOf?.() === "gasto"?.valueOf?.()) ? ("-S/ "+m_rx_state_?.["monto"]) : ("+S/ "+m_rx_state_?.["monto"]))))))))
    )
});

export const Button_button_962ebfe468a40462e9e5416d9bdddf2e_c5625cf3 = memo(({children}) => {
    const on_click_aac8eadb8eea13caf57967bb17a05d6b = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.ir_al_formulario", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_aac8eadb8eea13caf57967bb17a05d6b},children)
    )
});

export const Cond_comp_75cdfc66c4828ff5c805082a3cfdab92_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.hay_movimientos_filtrados_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_f4662dad7fbdc54d35fe94c953267f60_c5625cf3 = memo(({children}) => {
    const on_click_94a9657d06dc5848b498a569c80acd83 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___movimientos____movimiento_state.cargar_mas_filtrados", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cargar m\u00e1s movimientos",css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_94a9657d06dc5848b498a569c80acd83},children)
    )
});

export const Cond_comp_db58100d2baf1c61a869862277703bd2_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.cargando_mas_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Cond_comp_75b8c5080802699085c8b0fb71842cfe_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___movimientos____movimiento_state.tiene_mas_filtrados_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_f0eb09a1f32c19705a26d3a9e4e39143_c5625cf3 = memo(({children}) => {
    const on_click_67b354449bc51feee617f75625c94e68 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["width"] : "200px", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_67b354449bc51feee617f75625c94e68},children)
    )
});

export const Cond_comp_3fd346653c142083749c9c59dc47d1df_c5625cf3 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.is_authenticated_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});
