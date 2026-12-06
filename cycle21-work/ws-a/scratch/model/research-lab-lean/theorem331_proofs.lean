namespace GrokkingGeometry331
theorem exact_6cell_interpolation (m00 m10 m20 m01 m11 m21 : Int) :
    let b1 := m10 - m00
    let b2 := m01 - m00
    let c11 := m20 - 2 * m10 + m00
    let i12 := m11 - m10 - m01 + m00
    let c112 := (m21 - 2 * m11 + m01) - c11
    (m00 + b1 * 0 + b2 * 0 + c11 * 0 + i12 * 0 + c112 * 0 = m00) /\
    (m00 + b1 * 1 + b2 * 0 + c11 * 0 + i12 * 0 + c112 * 0 = m10) /\
    (m00 + b1 * 2 + b2 * 0 + c11 * 1 + i12 * 0 + c112 * 0 = m20) /\
    (m00 + b1 * 0 + b2 * 1 + c11 * 0 + i12 * 0 + c112 * 0 = m01) /\
    (m00 + b1 * 1 + b2 * 1 + c11 * 0 + i12 * 1 + c112 * 0 = m11) /\
    (m00 + b1 * 2 + b2 * 1 + c11 * 1 + i12 * 2 + c112 * 1 = m21) := by
    dsimp; refine ⟨by omega, by omega, by omega, by omega, by omega, by omega⟩
theorem exchangeable_t_mixture_second_diff (m00 m10 m20 m01 m11 m21 : Int) :
    let b1 := m10 - m00
    let b2 := m01 - m00
    let c11 := m20 - 2 * m10 + m00
    let i12 := m11 - m10 - m01 + m00
    let c112 := (m21 - 2 * m11 + m01) - c11
    let t0_3 := 3 * m00
    let t1_3 := 2 * m10 + m01
    let t2_3 := m20 + 2 * m11
    let t3_3 := 3 * m21
    (t2_3 - 2 * t1_3 + t0_3 = c11 + 2 * i12) /\
    (t3_3 - 2 * t2_3 + t1_3 = c11 + 2 * i12 + 3 * c112) := by
    dsimp; constructor <;> omega
theorem relu_coincidence_superadditivity (theta : Int) :
    let f00 : Int := 0
    let f10 : Int := 1 - theta
    let f20 : Int := 2 - theta
    f20 - 2 * f10 + f00 = theta := by
    dsimp; omega
end GrokkingGeometry331
