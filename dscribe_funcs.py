"""مولّد تلقائياً — مكتبة dscribe لـ APL.

مكتبة dscribe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dscribe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DSCRIBE_FUNCS = {
    "دسكريب_ديسكريبتورس_اكسف_ACSF": "dscribe.descriptors.acsf.ACSF",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_إنشاء": "dscribe.descriptors.acsf.ACSF.create",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_إنشاء_سينجل": "dscribe.descriptors.acsf.ACSF.create_single",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_جلب_رقم_من_فيتوريس": "dscribe.descriptors.acsf.ACSF.get_number_of_features",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ج_2_بارامس": "dscribe.descriptors.acsf.ACSF.validate_g2_params",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ج_3_بارامس": "dscribe.descriptors.acsf.ACSF.validate_g3_params",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ج_4_بارامس": "dscribe.descriptors.acsf.ACSF.validate_g4_params",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ج_5_بارامس": "dscribe.descriptors.acsf.ACSF.validate_g5_params",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ديريفاتيفيس_ميثود": "dscribe.descriptors.acsf.ACSF.validate_derivatives_method",
    "دسكريب_ديسكريبتورس_اكسف_ACSF_فاليدات_ر_كوت": "dscribe.descriptors.acsf.ACSF.validate_r_cut",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور": "dscribe.descriptors.descriptor.Descriptor",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_إنشاء": "dscribe.descriptors.descriptor.Descriptor.create",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_إنشاء_باراليل": "dscribe.descriptors.descriptor.Descriptor.create_parallel",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_جلب_رقم_من_فيتوريس": "dscribe.descriptors.descriptor.Descriptor.get_number_of_features",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_ديريفاتيفيس_باراليل": "dscribe.descriptors.descriptor.Descriptor.derivatives_parallel",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_اتوميك_أرقام": "dscribe.descriptors.descriptor.Descriptor.validate_atomic_numbers",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_بك": "dscribe.descriptors.descriptor.Descriptor.validate_pbc",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_بوسيتيونس": "dscribe.descriptors.descriptor.Descriptor.validate_positions",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_ديريفاتيفيس_ميثود": "dscribe.descriptors.descriptor.Descriptor.validate_derivatives_method",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_سبيسيس": "dscribe.descriptors.descriptor.Descriptor.validate_species",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فاليدات_سيل": "dscribe.descriptors.descriptor.Descriptor.validate_cell",
    "دسكريب_ديسكريبتورس_ديسكريبتور_ديسكريبتور_فورمات_اري": "dscribe.descriptors.descriptor.Descriptor.format_array",
    "دسكريب_ديسكريبتورس_ديسكريبتورجلوبال_ديسكريبتور_جلوبال": "dscribe.descriptors.descriptorglobal.DescriptorGlobal",
    "دسكريب_ديسكريبتورس_ديسكريبتورجلوبال_ديسكريبتور_جلوبال_ديريفاتيفيس": "dscribe.descriptors.descriptorglobal.DescriptorGlobal.derivatives",
    "دسكريب_ديسكريبتورس_ديسكريبتورجلوبال_ديسكريبتور_جلوبال_ديريفاتيفيس_سينجل": "dscribe.descriptors.descriptorglobal.DescriptorGlobal.derivatives_single",
    "دسكريب_ديسكريبتورس_ديسكريبتورجلوبال_ديسكريبتور_جلوبال_ديريفاتيفيس_نوميريكال": "dscribe.descriptors.descriptorglobal.DescriptorGlobal.derivatives_numerical",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال": "dscribe.descriptors.descriptorlocal.DescriptorLocal",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_ديريفاتيفيس": "dscribe.descriptors.descriptorlocal.DescriptorLocal.derivatives",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_ديريفاتيفيس_سينجل": "dscribe.descriptors.descriptorlocal.DescriptorLocal.derivatives_single",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_ديريفاتيفيس_نوميريكال": "dscribe.descriptors.descriptorlocal.DescriptorLocal.derivatives_numerical",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_فاليدات_ديريفاتيفيس_ميثود": "dscribe.descriptors.descriptorlocal.DescriptorLocal.validate_derivatives_method",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_ينيت_ديريفاتيفيس_اري": "dscribe.descriptors.descriptorlocal.DescriptorLocal.init_derivatives_array",
    "دسكريب_ديسكريبتورس_ديسكريبتورلوكال_ديسكريبتور_لوكال_ينيت_ديسكريبتور_اري": "dscribe.descriptors.descriptorlocal.DescriptorLocal.init_descriptor_array",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس": "dscribe.descriptors.descriptormatrix.DescriptorMatrix",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_إنشاء_سينجل": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.create_single",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_جلب_رقم_من_فيتوريس": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.get_number_of_features",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_جلب_ماتريكس": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.get_matrix",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_جلب_يجينسبيكتروم": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.get_eigenspectrum",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_رتّب": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.sort",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_رتّب_راندوملي": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.sort_randomly",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_زيرو_حشو": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.zero_pad",
    "دسكريب_ديسكريبتورس_ديسكريبتورماتريكس_ديسكريبتور_ماتريكس_ونفلاتين": "dscribe.descriptors.descriptormatrix.DescriptorMatrix.unflatten",
    "دسكريب_ديسكريبتورس_سوب_SOAP": "dscribe.descriptors.soap.SOAP",
    "دسكريب_ديسكريبتورس_سوب_SOAP_إنشاء": "dscribe.descriptors.soap.SOAP.create",
    "دسكريب_ديسكريبتورس_سوب_SOAP_إنشاء_سينجل": "dscribe.descriptors.soap.SOAP.create_single",
    "دسكريب_ديسكريبتورس_سوب_SOAP_بريبار_سينتيرس": "dscribe.descriptors.soap.SOAP.prepare_centers",
    "دسكريب_ديسكريبتورس_سوب_SOAP_جلب_باسيس_بولي": "dscribe.descriptors.soap.SOAP.get_basis_poly",
    "دسكريب_ديسكريبتورس_سوب_SOAP_جلب_باسيس_جتو": "dscribe.descriptors.soap.SOAP.get_basis_gto",
    "دسكريب_ديسكريبتورس_سوب_SOAP_جلب_رقم_من_فيتوريس": "dscribe.descriptors.soap.SOAP.get_number_of_features",
    "دسكريب_ديسكريبتورس_سوب_SOAP_جلب_كوتوف_بادينج": "dscribe.descriptors.soap.SOAP.get_cutoff_padding",
    "دسكريب_ديسكريبتورس_سوب_SOAP_جلب_لوكاتيون": "dscribe.descriptors.soap.SOAP.get_location",
    "دسكريب_ديسكريبتورس_سوب_SOAP_ديريفاتيفيس_اناليتيكال": "dscribe.descriptors.soap.SOAP.derivatives_analytical",
    "دسكريب_ديسكريبتورس_سوب_SOAP_ديريفاتيفيس_نوميريكال": "dscribe.descriptors.soap.SOAP.derivatives_numerical",
    "دسكريب_ديسكريبتورس_سوب_SOAP_فاليدات_ديريفاتيفيس_ميثود": "dscribe.descriptors.soap.SOAP.validate_derivatives_method",
    "دسكريب_ديسكريبتورس_سوب_SOAP_ينيت_ينتيرنال_اري": "dscribe.descriptors.soap.SOAP.init_internal_array",
    "دسكريب_ديسكريبتورس_سوب_SOAP_ينيت_ينتيرنال_ديف_اري": "dscribe.descriptors.soap.SOAP.init_internal_dev_array",
    "دسكريب_ديسكريبتورس_سينيماتريكس_سين_ماتريكس": "dscribe.descriptors.sinematrix.SineMatrix",
    "دسكريب_ديسكريبتورس_سينيماتريكس_سين_ماتريكس_إنشاء": "dscribe.descriptors.sinematrix.SineMatrix.create",
    "دسكريب_ديسكريبتورس_سينيماتريكس_سين_ماتريكس_جلب_ماتريكس": "dscribe.descriptors.sinematrix.SineMatrix.get_matrix",
    "دسكريب_ديسكريبتورس_فاليوجانوف_فال_وجانوف": "dscribe.descriptors.valleoganov.ValleOganov",
    "دسكريب_ديسكريبتورس_كاولومبماتريكس_كاولومب_ماتريكس": "dscribe.descriptors.coulombmatrix.CoulombMatrix",
    "دسكريب_ديسكريبتورس_كاولومبماتريكس_كاولومب_ماتريكس_إنشاء": "dscribe.descriptors.coulombmatrix.CoulombMatrix.create",
    "دسكريب_ديسكريبتورس_كاولومبماتريكس_كاولومب_ماتريكس_إنشاء_سينجل": "dscribe.descriptors.coulombmatrix.CoulombMatrix.create_single",
    "دسكريب_ديسكريبتورس_كاولومبماتريكس_كاولومب_ماتريكس_ديريفاتيفيس_نوميريكال": "dscribe.descriptors.coulombmatrix.CoulombMatrix.derivatives_numerical",
    "دسكريب_ديسكريبتورس_لمبتر_LMBTR": "dscribe.descriptors.lmbtr.LMBTR",
    "دسكريب_ديسكريبتورس_لمبتر_LMBTR_إنشاء": "dscribe.descriptors.lmbtr.LMBTR.create",
    "دسكريب_ديسكريبتورس_لمبتر_LMBTR_إنشاء_سينجل": "dscribe.descriptors.lmbtr.LMBTR.create_single",
    "دسكريب_ديسكريبتورس_لمبتر_LMBTR_جلب_رقم_من_فيتوريس": "dscribe.descriptors.lmbtr.LMBTR.get_number_of_features",
    "دسكريب_ديسكريبتورس_لمبتر_LMBTR_جلب_لوكاتيون": "dscribe.descriptors.lmbtr.LMBTR.get_location",
    "دسكريب_ديسكريبتورس_مبتر_MBTR": "dscribe.descriptors.mbtr.MBTR",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_إنشاء": "dscribe.descriptors.mbtr.MBTR.create",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_إنشاء_سينجل": "dscribe.descriptors.mbtr.MBTR.create_single",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_جلب_رقم_من_فيتوريس": "dscribe.descriptors.mbtr.MBTR.get_number_of_features",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_جلب_لوكاتيون": "dscribe.descriptors.mbtr.MBTR.get_location",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_ديريفاتيفيس_اناليتيكال": "dscribe.descriptors.mbtr.MBTR.derivatives_analytical",
    "دسكريب_ديسكريبتورس_مبتر_MBTR_فاليدات_ديريفاتيفيس_ميثود": "dscribe.descriptors.mbtr.MBTR.validate_derivatives_method",
    "دسكريب_ديسكريبتورس_مبتر_تشيك_جريد": "dscribe.descriptors.mbtr.check_grid",
    "دسكريب_ديسكريبتورس_مبتر_تشيك_جيوميتري": "dscribe.descriptors.mbtr.check_geometry",
    "دسكريب_ديسكريبتورس_مبتر_تشيك_ويغتينج": "dscribe.descriptors.mbtr.check_weighting",
    "دسكريب_ديسكريبتورس_يوالدسوماتريكس_يوالد_مجموع_ماتريكس": "dscribe.descriptors.ewaldsummatrix.EwaldSumMatrix",
    "دسكريب_ديسكريبتورس_يوالدسوماتريكس_يوالد_مجموع_ماتريكس_إنشاء": "dscribe.descriptors.ewaldsummatrix.EwaldSumMatrix.create",
    "دسكريب_ديسكريبتورس_يوالدسوماتريكس_يوالد_مجموع_ماتريكس_إنشاء_سينجل": "dscribe.descriptors.ewaldsummatrix.EwaldSumMatrix.create_single",
    "دسكريب_ديسكريبتورس_يوالدسوماتريكس_يوالد_مجموع_ماتريكس_جلب_ماتريكس": "dscribe.descriptors.ewaldsummatrix.EwaldSumMatrix.get_matrix",
    "دسكريب_كور_سيستيم_سيستيم": "dscribe.core.system.System",
    "دسكريب_كور_سيستيم_سيستيم_إلى_سكاليد": "dscribe.core.system.System.to_scaled",
    "دسكريب_كور_سيستيم_سيستيم_إلى_كارتيسيان": "dscribe.core.system.System.to_cartesian",
    "دسكريب_كور_سيستيم_سيستيم_جلب_ديسبلاسيمينت_تينسور": "dscribe.core.system.System.get_displacement_tensor",
    "دسكريب_كور_سيستيم_سيستيم_جلب_ديستانك_ماتريكس": "dscribe.core.system.System.get_distance_matrix",
    "دسكريب_كور_سيستيم_سيستيم_جلب_ديستانك_ماتريكس_ويثين_راديوس": "dscribe.core.system.System.get_distance_matrix_within_radius",
    "دسكريب_كور_سيستيم_سيستيم_جلب_سيل_ينفيرس": "dscribe.core.system.System.get_cell_inverse",
    "دسكريب_كور_سيستيم_سيستيم_جلب_ينفيرس_ديستانك_ماتريكس": "dscribe.core.system.System.get_inverse_distance_matrix",
    "دسكريب_كور_سيستيم_سيستيم_ضبط_بك": "dscribe.core.system.System.set_pbc",
    "دسكريب_كور_سيستيم_سيستيم_ضبط_بوسيتيونس": "dscribe.core.system.System.set_positions",
    "دسكريب_كور_سيستيم_سيستيم_ضبط_سكاليد_بوسيتيونس": "dscribe.core.system.System.set_scaled_positions",
    "دسكريب_كور_سيستيم_سيستيم_ضبط_سيل": "dscribe.core.system.System.set_cell",
    "دسكريب_كور_سيستيم_سيستيم_فروم_اتومس": "dscribe.core.system.System.from_atoms",
    "دسكريب_كور_لاتيك_لاتيك": "dscribe.core.lattice.Lattice",
    "دسكريب_كور_لاتيك_لاتيك_جلب_بوينتس_ين_سفير": "dscribe.core.lattice.Lattice.get_points_in_sphere",
    "دسكريب_كور_لاتيك_لاتيك_جلب_كارتيسيان_كوردس": "dscribe.core.lattice.Lattice.get_cartesian_coords",
    "دسكريب_كور_لاتيك_لاتيك_جلب_كسري_كوردس": "dscribe.core.lattice.Lattice.get_fractional_coords",
    "دسكريب_كيرنيلس_افيراجيكيرنيل_متوسط_كيرنيل": "dscribe.kernels.averagekernel.AverageKernel",
    "دسكريب_كيرنيلس_افيراجيكيرنيل_متوسط_كيرنيل_جلب_جلوبال_سيميلاريتي": "dscribe.kernels.averagekernel.AverageKernel.get_global_similarity",
    "دسكريب_كيرنيلس_ريماتشكيرنيل_RE_طابق_كيرنيل": "dscribe.kernels.rematchkernel.REMatchKernel",
    "دسكريب_كيرنيلس_ريماتشكيرنيل_RE_طابق_كيرنيل_جلب_جلوبال_سيميلاريتي": "dscribe.kernels.rematchkernel.REMatchKernel.get_global_similarity",
    "دسكريب_كيرنيلس_لوكالسيميلاريتيكيرنيل_لوكال_سيميلاريتي_كيرنيل": "dscribe.kernels.localsimilaritykernel.LocalSimilarityKernel",
    "دسكريب_كيرنيلس_لوكالسيميلاريتيكيرنيل_لوكال_سيميلاريتي_كيرنيل_إنشاء": "dscribe.kernels.localsimilaritykernel.LocalSimilarityKernel.create",
    "دسكريب_كيرنيلس_لوكالسيميلاريتيكيرنيل_لوكال_سيميلاريتي_كيرنيل_جلب_بيرويس_ماتريكس": "dscribe.kernels.localsimilaritykernel.LocalSimilarityKernel.get_pairwise_matrix",
    "دسكريب_كيرنيلس_لوكالسيميلاريتيكيرنيل_لوكال_سيميلاريتي_كيرنيل_جلب_جلوبال_سيميلاريتي": "dscribe.kernels.localsimilaritykernel.LocalSimilarityKernel.get_global_similarity",
    "دسكريب_وتيلس_إحصاءات_سيستيم_إحصاءات": "dscribe.utils.stats.system_stats",
    "دسكريب_وتيلس_جيوميتري_جلب_ادجاسينسي_قائمة": "dscribe.utils.geometry.get_adjacency_list",
    "دسكريب_وتيلس_جيوميتري_جلب_ادجاسينسي_ماتريكس": "dscribe.utils.geometry.get_adjacency_matrix",
    "دسكريب_وتيلس_جيوميتري_جلب_يكستينديد_سيستيم": "dscribe.utils.geometry.get_extended_system",
    "دسكريب_وتيلس_ديمينسيوناليتي_هل_1_د": "dscribe.utils.dimensionality.is1d",
    "دسكريب_وتيلس_ديمينسيوناليتي_هل_2_د": "dscribe.utils.dimensionality.is2d",
    "دسكريب_وتيلس_سبيسيس_جلب_اتوميك_أرقام": "dscribe.utils.species.get_atomic_numbers",
    "دسكريب_وتيلس_سبيسيس_سيمبولس_إلى_أرقام": "dscribe.utils.species.symbols_to_numbers",
    "دسكريب_يكست_ACSF_غلاف": "dscribe.ext.ACSFWrapper",
    "دسكريب_يكست_ACSF_غلاف_إنشاء": "dscribe.ext.ACSFWrapper.create",
    "دسكريب_يكست_ACSF_غلاف_جلب_رقم_من_فيتوريس": "dscribe.ext.ACSFWrapper.get_number_of_features",
    "دسكريب_يكست_MBTR_غلاف": "dscribe.ext.MBTRWrapper",
    "دسكريب_يكست_MBTR_غلاف_جلب_ك_1": "dscribe.ext.MBTRWrapper.get_k1",
    "دسكريب_يكست_MBTR_غلاف_جلب_ك_2": "dscribe.ext.MBTRWrapper.get_k2",
    "دسكريب_يكست_MBTR_غلاف_جلب_ك_2_لوكال": "dscribe.ext.MBTRWrapper.get_k2_local",
    "دسكريب_يكست_MBTR_غلاف_جلب_ك_3": "dscribe.ext.MBTRWrapper.get_k3",
    "دسكريب_يكست_MBTR_غلاف_جلب_ك_3_لوكال": "dscribe.ext.MBTRWrapper.get_k3_local",
    "دسكريب_يكست_SOAP_كثير_حدود": "dscribe.ext.SOAPPolynomial",
    "دسكريب_يكست_SOAP_كثير_حدود_إنشاء": "dscribe.ext.SOAPPolynomial.create",
    "دسكريب_يكست_SOAP_كثير_حدود_ديريفاتيفيس_نوميريكال": "dscribe.ext.SOAPPolynomial.derivatives_numerical",
    "دسكريب_يكست_سوبجتو": "dscribe.ext.SOAPGTO",
    "دسكريب_يكست_سوبجتو_إنشاء": "dscribe.ext.SOAPGTO.create",
    "دسكريب_يكست_سوبجتو_ديريفاتيفيس_اناليتيكال": "dscribe.ext.SOAPGTO.derivatives_analytical",
    "دسكريب_يكست_سوبجتو_ديريفاتيفيس_نوميريكال": "dscribe.ext.SOAPGTO.derivatives_numerical",
    "دسكريب_يكست_سيستيم": "dscribe.ext.System",
    "دسكريب_يكست_سيل_قائمة": "dscribe.ext.CellList",
    "دسكريب_يكست_سيل_قائمة_جلب_نيغباورس_فور_بوسيتيون": "dscribe.ext.CellList.get_neighbours_for_position",
    "دسكريب_يكست_سيل_قائمة_جلب_نيغباورس_فور_فهرس": "dscribe.ext.CellList.get_neighbours_for_index",
    "دسكريب_يكست_سيل_قائمة_نتيجة": "dscribe.ext.CellListResult",
    "دسكريب_يكست_كاولومب_ماتريكس": "dscribe.ext.CoulombMatrix",
    "دسكريب_يكست_كاولومب_ماتريكس_إنشاء": "dscribe.ext.CoulombMatrix.create",
    "دسكريب_يكست_كاولومب_ماتريكس_ديريفاتيفيس_نوميريكال": "dscribe.ext.CoulombMatrix.derivatives_numerical",
}

DSCRIBE_CONSTS = {
}

IMPORT_MODULES = ['dscribe', 'dscribe.core.lattice', 'dscribe.core.system', 'dscribe.descriptors.acsf', 'dscribe.descriptors.coulombmatrix', 'dscribe.descriptors.descriptor', 'dscribe.descriptors.descriptorglobal', 'dscribe.descriptors.descriptorlocal', 'dscribe.descriptors.descriptormatrix', 'dscribe.descriptors.ewaldsummatrix', 'dscribe.descriptors.lmbtr', 'dscribe.descriptors.mbtr', 'dscribe.descriptors.sinematrix', 'dscribe.descriptors.soap', 'dscribe.descriptors.valleoganov', 'dscribe.ext', 'dscribe.kernels.averagekernel', 'dscribe.kernels.localsimilaritykernel', 'dscribe.kernels.rematchkernel', 'dscribe.utils.dimensionality', 'dscribe.utils.geometry', 'dscribe.utils.species', 'dscribe.utils.stats']
IMPORT_CHECK = r"(?<![\w.])(?:dscribe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DSCRIBE_HELP = [
    "# dscribe - مكتبة dscribe للغة APL",
]

_DSCRIBE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dscribe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DSCRIBE_CONSTS:
        return DSCRIBE_CONSTS[word]
    if word in DSCRIBE_FUNCS:
        return DSCRIBE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DSCRIBE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DSCRIBE_TOKEN.sub(_dscribe_replace, text)
