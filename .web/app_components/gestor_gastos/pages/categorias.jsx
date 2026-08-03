
import {Fragment,memo,useCallback,useContext,useEffect} from "react"
import {ReflexEvent,applyEventActions,isTrue} from "$/utils/state"
import {Box as RadixThemesBox,Button as RadixThemesButton,Flex as RadixThemesFlex,Text as RadixThemesText} from "@radix-ui/themes"
import {StateContexts,addEvents} from "$/utils/context"
import {jsx} from "@emotion/react"








export const Flex_flex_974dfd76c007e962f64b12983a0cfaaf_958ba6c5 = memo(({children}) => {
    const on_click_8aa949fdd383754858df46df450734be = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_al_dashboard", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_8aa949fdd383754858df46df450734be},children)
    )
});

export const Flex_flex_e62201b9b7cf50001aadf9aaeb862917_958ba6c5 = memo(({children}) => {
    const on_click_b469646c5e91a7d6b5c3395a1e79e756 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_b469646c5e91a7d6b5c3395a1e79e756},children)
    )
});

export const Flex_flex_9cf56b8bb105f3fcaa0db376288e35a7_958ba6c5 = memo(({children}) => {
    const on_click_444596cd768f74235dbae5a00e5d513b = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_ajustes", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB08" }), ["width"] : "100%" }),direction:"row",onClick:on_click_444596cd768f74235dbae5a00e5d513b},children)
    )
});

export const Flex_flex_40fa7c38860f2a9fd49ba0ddc6a351df_958ba6c5 = memo(({children}) => {
    const on_click_0dd0723a11d249be997873c1efbe67a6 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.toggle_logout_dialog", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "12px 20px", ["borderRadius"] : "10px", ["color"] : "#DC2626", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#DC262608" }), ["width"] : "100%" }),direction:"row",onClick:on_click_0dd0723a11d249be997873c1efbe67a6},children)
    )
});

export const Button_button_bcd3e6a870ee42db1680303e6168c130_958ba6c5 = memo(({children}) => {
    const on_click_871f8da7be8a9f3710f2b64b84ed2b32 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.cancel_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cancelar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_871f8da7be8a9f3710f2b64b84ed2b32},children)
    )
});

export const Button_button_5028f33d777bf8333078792f7260a251_958ba6c5 = memo(({children}) => {
    const on_click_d1f1f87d91517233c6999617da6ba69d = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.confirm_logout", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Confirmar cierre de sesi\u00f3n",css:({ ["width"] : "50%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#DC2626", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["opacity"] : 0.9 }) }),onClick:on_click_d1f1f87d91517233c6999617da6ba69d},children)
    )
});

export const Cond_comp_8a48e116bf1d01965f0688e4e504289c_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.show_logout_dialog_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Bare_comp_a07091c808f83ca33302eadb3aa41d5b_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.categoria_activa_rx_state_?.["icono"]
    )
});

export const Bare_comp_70c24ca5fcc53a527ce112584a7f6236_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.categoria_activa_rx_state_?.["nombre"]
    )
});

export const Text_text_4630191f2b35d3c90dd2e0c58bba81fa_958ba6c5 = memo(({children}) => {
    const on_click_b2d7027c26fd9a96b188d7e7895dda36 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.cerrar_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesText,{"aria-label":"Cerrar movimientos",as:"p",css:({ ["fontSize"] : "18px", ["color"] : "#64748B", ["cursor"] : "pointer" }),onClick:on_click_b2d7027c26fd9a96b188d7e7895dda36},children)
    )
});

export const Foreach_comp_d653dc04fa8654dcc9c01417d419bed2_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        Array.prototype.map.call(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.movimientos_categoria_rx_state_ ?? [],((m_rx_state_,index_a11d272e345ae0206655af59b2295c9b)=>(jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["width"] : "100%", ["padding"] : "10px 0", ["borderBottom"] : "1px solid #E2E8F0" }),direction:"row",key:index_a11d272e345ae0206655af59b2295c9b},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "13px", ["color"] : "#64748B", ["width"] : "100px" })},m_rx_state_?.["fecha"]),jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "14px", ["color"] : "#1E293B", ["flex"] : "1" })},(!((m_rx_state_?.["concepto"]?.valueOf?.() === ""?.valueOf?.())) ? m_rx_state_?.["concepto"] : "Sin descripci\u00f3n")),jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "14px", ["fontWeight"] : "600", ["color"] : "#DC2626" })},("-S/ "+m_rx_state_?.["monto"]))))))
    )
});

export const Button_button_4ea75cbe43d44dd6f1801220eb1a05ed_958ba6c5 = memo(({children}) => {
    const on_click_b2d7027c26fd9a96b188d7e7895dda36 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.cerrar_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Cerrar movimientos",css:({ ["width"] : "100%", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#F8FAFC", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }), ["mt"] : "8px" }),onClick:on_click_b2d7027c26fd9a96b188d7e7895dda36},children)
    )
});

export const Cond_comp_c9bcb36aa7311e9449a8d0fc2865eeee_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.mostrar_movimientos_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_c322a9d203bdcf2ab1313136b36de7cb_958ba6c5 = memo(({children}) => {
    const on_click_15ae9a6ac0d2c2d2909aa88f34bd45ca = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.mes_anterior", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Mes anterior",css:({ ["width"] : "36px", ["height"] : "36px", ["fontSize"] : "14px", ["borderRadius"] : "8px", ["background"] : "#FFFFFF", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_15ae9a6ac0d2c2d2909aa88f34bd45ca},children)
    )
});

export const Bare_comp_48c85a4143dfe7de295f2cf16a5cdb5c_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state.mes_label_rx_state_
    )
});

export const Button_button_4a37f4bfa20c2be88db30dd395a9b34c_958ba6c5 = memo(({children}) => {
    const on_click_8e3f38babed67cd1a92993cb7bf2e084 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.mes_siguiente", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{"aria-label":"Mes siguiente",css:({ ["width"] : "36px", ["height"] : "36px", ["fontSize"] : "14px", ["borderRadius"] : "8px", ["background"] : "#FFFFFF", ["color"] : "#1E293B", ["border"] : "1px solid #E2E8F0", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#E2E8F0" }) }),onClick:on_click_8e3f38babed67cd1a92993cb7bf2e084},children)
    )
});

export const Bare_comp_a214e46e1172f7d98227c16761fcba94_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        ("S/ "+(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.total_gastos_categorias_rx_state_.toLocaleString('en-US', ((decimals) => ({minimumFractionDigits: decimals, maximumFractionDigits: decimals}))(2)).replaceAll(',', ",")))
    )
});

export const Bare_comp_4cc2c7dee13e275d8b65438fe0d92158_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.cantidad_categorias_rx_state_
    )
});

export const Center_flex_4bad3faf5b9a5ae02e84b462248f0863_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        jsx(RadixThemesFlex,{css:({ ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center", ["width"] : "230px", ["height"] : "230px", ["borderRadius"] : "50%", ["background"] : reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.pie_gradient_rx_state_ })},children)
    )
});

export const Foreach_comp_8fcc63f236964f95f98fa014a121386c_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        Array.prototype.map.call(reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.resumen_categorias_rx_state_ ?? [],((c_rx_state_,index_a11d272e345ae0206655af59b2295c9b)=>(jsx(RadixThemesBox,{"aria-label":("Ver movimientos de "+c_rx_state_?.["nombre"]),css:({ ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#2563EB04" }) }),key:index_a11d272e345ae0206655af59b2295c9b,onClick:((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ver_movimientos", ({ ["cat_id"] : c_rx_state_?.["id"] }), ({  })))], [_e], ({  }))))},jsx(RadixThemesFlex,{align:"center",css:({ ["gap"] : "3", ["padding"] : "14px 0", ["borderBottom"] : "1px solid #E2E8F0" }),direction:"row"},jsx(RadixThemesBox,{css:({ ["width"] : "40px", ["height"] : "40px", ["background"] : (c_rx_state_?.["color"]+"18"), ["borderRadius"] : "10px", ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center" })},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "18px" })},c_rx_state_?.["icono"])),jsx(RadixThemesBox,{css:({ ["flex"] : "1" })},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "14px", ["fontWeight"] : "500", ["color"] : "#1E293B" })},c_rx_state_?.["nombre"]),jsx(RadixThemesBox,{css:({ ["width"] : "100%", ["height"] : "6px", ["background"] : "#F1F5F9", ["borderRadius"] : "999px", ["mt"] : "6px" })},jsx(RadixThemesBox,{css:({ ["width"] : (c_rx_state_?.["porcentaje"]+"%"), ["height"] : "6px", ["background"] : c_rx_state_?.["color"], ["borderRadius"] : "999px" })},))),jsx(RadixThemesBox,{css:({ ["textAlign"] : "right" })},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "13px", ["color"] : "#64748B" })},(c_rx_state_?.["porcentaje"]+"%")),jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "15px", ["fontWeight"] : "600", ["color"] : "#1E293B" })},("S/ "+c_rx_state_?.["total"]))))))))
    )
});

export const Button_button_79c6cd1312ce41a39e7d36e97ed06786_958ba6c5 = memo(({children}) => {
    const on_click_b469646c5e91a7d6b5c3395a1e79e756 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.gestor_gastos___states___categorias____categorias_state.ir_a_movimientos", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_b469646c5e91a7d6b5c3395a1e79e756},children)
    )
});

export const Cond_comp_65c8c11b9363ac7628e2589a4d75bba1_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state__gestor_gastos___states___categorias____categorias_state.hay_gastos_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});

export const Button_button_f0eb09a1f32c19705a26d3a9e4e39143_958ba6c5 = memo(({children}) => {
    const on_click_67b354449bc51feee617f75625c94e68 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.gestor_gastos___states___login____login_state.ir_al_login", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])



    return(
        jsx(RadixThemesButton,{css:({ ["width"] : "200px", ["height"] : "44px", ["fontSize"] : "14px", ["fontWeight"] : "600", ["borderRadius"] : "10px", ["background"] : "#2563EB", ["color"] : "white", ["border"] : "none", ["cursor"] : "pointer", ["&:hover"] : ({ ["background"] : "#1D4ED8" }) }),onClick:on_click_67b354449bc51feee617f75625c94e68},children)
    )
});

export const Cond_comp_3fd346653c142083749c9c59dc47d1df_958ba6c5 = memo(({children}) => {
    const reflex___state____state__gestor_gastos___states___login____login_state = useContext(StateContexts.reflex___state____state__gestor_gastos___states___login____login_state)



    return(
        (reflex___state____state__gestor_gastos___states___login____login_state.is_authenticated_rx_state_?(children?.at?.(0)):(children?.at?.(1)))
    )
});
