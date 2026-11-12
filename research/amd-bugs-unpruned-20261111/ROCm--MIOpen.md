# ROCm/MIOpen: unpruned collection

All rows are retained for later review. Collection is not technical validation.

| Record | State | Evidence | Title |
|---|---|---|---|
| [issue #5](https://github.com/ROCm/MIOpen/issues/5) | closed | discussion | Found a misused OpenCL API in handelocl.cpp.  |
| [issue #8](https://github.com/ROCm/MIOpen/issues/8) | closed | discussion | Memory access fault in miopenGemm |
| [issue #9](https://github.com/ROCm/MIOpen/issues/9) | closed | discussion | Array Access Out of Bounds in OCL Kernel MIOpenConvUniC |
| [issue #10](https://github.com/ROCm/MIOpen/issues/10) | closed | discussion | A little bug when running softmax with debug version |
| [issue #13](https://github.com/ROCm/MIOpen/issues/13) | closed | discussion | 1x1 kernel hangs indefinitely in `miopenFindConvolutionBackwardWeightsAlgorithm` |
| [pull_request #64](https://github.com/ROCm/MIOpen/pull/64) | closed | patch not collected | Fix misleading comment. |
| [issue #74](https://github.com/ROCm/MIOpen/issues/74) | closed | discussion | Invalid Work Group Size for Incorrect `local_work_dim` Value |
| [issue #77](https://github.com/ROCm/MIOpen/issues/77) | closed | discussion | Results of ConvBwdWeightsAlgoDirect and ConvBwdWeightsAlgoGEMM mismatch for some specific parameters |
| [issue #79](https://github.com/ROCm/MIOpen/issues/79) | closed | discussion | [BUG] Wrong result for `miopenOpTensor()` |
| [issue #80](https://github.com/ROCm/MIOpen/issues/80) | closed | discussion | Support for arbitrary strides |
| [issue #86](https://github.com/ROCm/MIOpen/issues/86) | closed | discussion | MIOpenBatchNormFwdTrainSpatial.cl kernel bug |
| [issue #92](https://github.com/ROCm/MIOpen/issues/92) | closed | discussion | miopenOpTensor gives nan for certain inputs |
| [issue #94](https://github.com/ROCm/MIOpen/issues/94) | closed | discussion | When will you fix GFX803 issues? |
| [issue #97](https://github.com/ROCm/MIOpen/issues/97) | closed | discussion | Wrong results for ConvBwdWeightsAlgoDirect() |
| [issue #98](https://github.com/ROCm/MIOpen/issues/98) | closed | discussion | Wrong results for miopenTransformTensor() from MIOpen 1.8 |
| [issue #102](https://github.com/ROCm/MIOpen/issues/102) | closed | discussion | Memory access fault on gfx 906 during FindConvFwdAlgorithm |
| [issue #104](https://github.com/ROCm/MIOpen/issues/104) | closed | discussion | MIOpenBatchNormBwdPerAct.cl kernel bug |
| [issue #112](https://github.com/ROCm/MIOpen/issues/112) | closed | discussion | MIOpenSoftmax.cl kernel bug |
| [pull_request #116](https://github.com/ROCm/MIOpen/pull/116) | closed | patch not collected | Fix doxygen comment of miopenCreateWithStream API. |
| [issue #117](https://github.com/ROCm/MIOpen/issues/117) | closed | discussion | MIOpen using wrong ISA for certain convolution operations |
| [issue #119](https://github.com/ROCm/MIOpen/issues/119) | closed | discussion | Wrong args voided at that line |
| [issue #122](https://github.com/ROCm/MIOpen/issues/122) | closed | discussion | User database file corrupted under Windows |
| [issue #133](https://github.com/ROCm/MIOpen/issues/133) | closed | discussion | GFX906: MIOpen Conv2D reports error on This Case |
| [issue #135](https://github.com/ROCm/MIOpen/issues/135) | closed | discussion | AsmConv1x1U may produce wrong results on gfx803 |
| [issue #142](https://github.com/ROCm/MIOpen/issues/142) | closed | discussion | [test_conv2d] Memory access fault |
| [issue #148](https://github.com/ROCm/MIOpen/issues/148) | closed | discussion | Large convolution unit test in pyTorch gives seg fault |
| [issue #168](https://github.com/ROCm/MIOpen/issues/168) | closed | discussion | Issue observed on CI occasionally (moved from #142) |
| [issue #180](https://github.com/ROCm/MIOpen/issues/180) | closed | discussion | [test_conv2d] wrong behavior with Invalid group number |
| [issue #187](https://github.com/ROCm/MIOpen/issues/187) | closed | discussion | SQLite DB calling SQLExec with invalid database |
| [pull_request #192](https://github.com/ROCm/MIOpen/pull/192) | merged | patch not collected | iGemm: Reduce address calculation for stride > 1 |
| [pull_request #194](https://github.com/ROCm/MIOpen/pull/194) | merged | patch not collected | Fix empty path in perf db |
| [issue #199](https://github.com/ROCm/MIOpen/issues/199) | closed | discussion | GPU Kernel Time Elapsed reported in MIOpenDriver invalid for certain specific scenarios |
| [pull_request #200](https://github.com/ROCm/MIOpen/pull/200) | merged | patch not collected | Fix backward weight igemm kernel time bug |
| [pull_request #210](https://github.com/ROCm/MIOpen/pull/210) | closed | patch not collected | Rework #152 to add invoker |
| [pull_request #212](https://github.com/ROCm/MIOpen/pull/212) | merged | patch not collected | [NFC] Fix annoying build warnings and clang-tidy errors in ROCm 3.3 |
| [issue #218](https://github.com/ROCm/MIOpen/issues/218) | closed | discussion | Workspace needed for sub-sample |
| [pull_request #220](https://github.com/ROCm/MIOpen/pull/220) | merged | patch not collected | [test_immed_conv][test_conv] Fixes related to workspace size etc. |
| [pull_request #224](https://github.com/ROCm/MIOpen/pull/224) | merged | patch not collected | Fix static depends argument |
| [pull_request #227](https://github.com/ROCm/MIOpen/pull/227) | merged | patch not collected | Fix test for DB Conflict |
| [issue #235](https://github.com/ROCm/MIOpen/issues/235) | closed | discussion | `PrecompileSolutions` needs some assessments and fixes. |
| [issue #238](https://github.com/ROCm/MIOpen/issues/238) | closed | discussion | Wrong workspace calculation/allocation disallows running xdlops bwd v1r1 kernels  |
| [pull_request #240](https://github.com/ROCm/MIOpen/pull/240) | merged | patch not collected | Fix Jenkins issue |
| [pull_request #245](https://github.com/ROCm/MIOpen/pull/245) | merged | patch not collected | prevent v4r4 wrw use for backward data |
| [issue #248](https://github.com/ROCm/MIOpen/issues/248) | closed | discussion | MIOpen BatchNorm results in NaN in pyTorch |
| [pull_request #253](https://github.com/ROCm/MIOpen/pull/253) | merged | patch not collected | Tidy fix in ConvHipImplicitGemmV4R4WrW |
| [issue #258](https://github.com/ROCm/MIOpen/issues/258) | closed | discussion | test_cache build failure |
| [pull_request #259](https://github.com/ROCm/MIOpen/pull/259) | merged | patch not collected | fix package name for miopenkernels package |
| [issue #268](https://github.com/ROCm/MIOpen/issues/268) | closed | discussion | lstm unit test segfault on CI |
| [pull_request #271](https://github.com/ROCm/MIOpen/pull/271) | merged | patch not collected | [Hotfix] Disable stride > 1 optimization for v4r4_gen solver |
| [pull_request #276](https://github.com/ROCm/MIOpen/pull/276) | merged | patch not collected | [fix] Remove pure fp16 Winograd kernels |
| [issue #285](https://github.com/ROCm/MIOpen/issues/285) | closed | discussion | [Test][CI][gfx1030][test_soft_max] Investigate & fix soft_max failures and instabilities |
| [pull_request #288](https://github.com/ROCm/MIOpen/pull/288) | merged | patch not collected | Fix sqlite multithreading issues |
| [issue #291](https://github.com/ROCm/MIOpen/issues/291) | closed | discussion | MIOpen abort when there's no /tmp folder |
| [pull_request #292](https://github.com/ROCm/MIOpen/pull/292) | merged | patch not collected | [Hotfix] fix vector_load in v4r4_gen solver for dilation_w > 1 |
| [pull_request #294](https://github.com/ROCm/MIOpen/pull/294) | merged | patch not collected | Fix readonlyramdb MT issue |
| [pull_request #295](https://github.com/ROCm/MIOpen/pull/295) | merged | patch not collected | Igemm Remove old static_assert from v4r4_gen kernel |
| [pull_request #296](https://github.com/ROCm/MIOpen/pull/296) | merged | patch not collected | [driver] Fix wrong WS passed to Backward and WrW Find() calls. |
| [issue #306](https://github.com/ROCm/MIOpen/issues/306) | closed | discussion | std::logic_error in SQLite deleter  |
| [pull_request #308](https://github.com/ROCm/MIOpen/pull/308) | merged | patch not collected | [driver] Verification fixes |
| [pull_request #314](https://github.com/ROCm/MIOpen/pull/314) | merged | patch not collected | Refactored xdlops validation in the iGemm solver |
| [pull_request #328](https://github.com/ROCm/MIOpen/pull/328) | merged | patch not collected | Fix SQLite `std::logic_error` |
| [issue #330](https://github.com/ROCm/MIOpen/issues/330) | closed | discussion | FP16 Transpose3d Conv throws runtime error |
| [pull_request #331](https://github.com/ROCm/MIOpen/pull/331) | merged | patch not collected | [igemm]prevent v1r1 bwd 3d fp16 until we use v2 gridwise |
| [pull_request #342](https://github.com/ROCm/MIOpen/pull/342) | merged | patch not collected | Disable sys/user db for file based kernel cache |
| [pull_request #344](https://github.com/ROCm/MIOpen/pull/344) | merged | patch not collected | Guard atomic fadd, so only hardware having support will see it |
| [issue #345](https://github.com/ROCm/MIOpen/issues/345) | closed | discussion | Missing Find Db Files |
| [issue #353](https://github.com/ROCm/MIOpen/issues/353) | closed | discussion | Bug in ConvOclBwdWrW53 isApplicable |
| [pull_request #354](https://github.com/ROCm/MIOpen/pull/354) | merged | patch not collected | add direction check to ConvOclBwdWrW53  IsApplicable |
| [pull_request #362](https://github.com/ROCm/MIOpen/pull/362) | merged | patch not collected | Fix nan issue in bwd v1r1 kernel |
| [pull_request #363](https://github.com/ROCm/MIOpen/pull/363) | merged | patch not collected | Remove old solvers reintroduced in #360 |
| [issue #365](https://github.com/ROCm/MIOpen/issues/365) | closed | discussion | 3D pooling regression in TF unit tests with MIOpen from ROCm 3.7RC1 |
| [pull_request #368](https://github.com/ROCm/MIOpen/pull/368) | merged | patch not collected | refactor fwd v4r1 dynamic solver to be non-tunable. |
| [pull_request #370](https://github.com/ROCm/MIOpen/pull/370) | merged | patch not collected | Dynamic igemm wrw update |
| [issue #377](https://github.com/ROCm/MIOpen/issues/377) | closed | discussion | FP16 xdlops regression after PR #323 |
| [pull_request #379](https://github.com/ROCm/MIOpen/pull/379) | merged | patch not collected | Workaround performance regression for M/N repeats in xdlops-gemm  |
| [issue #381](https://github.com/ROCm/MIOpen/issues/381) | closed | discussion | ResNext3D layer selected incorrectly large WSS causing OOM failure |
| [pull_request #382](https://github.com/ROCm/MIOpen/pull/382) | merged | patch not collected | [Fix] workspace size calc of gemm for group_conv |
| [pull_request #383](https://github.com/ROCm/MIOpen/pull/383) | closed | patch not collected | Workaround SWDEV_247082 |
| [pull_request #385](https://github.com/ROCm/MIOpen/pull/385) | merged | patch not collected | Disable faulty compiler option for global addressing using SGPR |
| [pull_request #386](https://github.com/ROCm/MIOpen/pull/386) | closed | patch not collected | Remove repeated hip compiler args |
| [pull_request #389](https://github.com/ROCm/MIOpen/pull/389) | merged | patch not collected | Tuning update with gfx908 + gemm workspace size fix (in find-db) |
| [issue #390](https://github.com/ROCm/MIOpen/issues/390) | closed | discussion | Memory access fault by GPU when MIOPEN_FIND_ENFORCE=3 for CBAInfer |
| [issue #393](https://github.com/ROCm/MIOpen/issues/393) | closed | discussion | > ...the same accuracy as GEMM... |
| [pull_request #402](https://github.com/ROCm/MIOpen/pull/402) | merged | patch not collected | fix pooling bwd index error |
| [issue #406](https://github.com/ROCm/MIOpen/issues/406) | closed | discussion | Implement workaround for correctness problems in ConvHipImplicitGemmV4R4GenWrWXdlops |
| [pull_request #409](https://github.com/ROCm/MIOpen/pull/409) | merged | patch not collected | Workaround for the failure of ConvHipImplicitGemmV4R4GenWrWXdlops |
| [issue #411](https://github.com/ROCm/MIOpen/issues/411) | closed | discussion | ConvBinWinogradRxSf2x3 bug |
| [issue #414](https://github.com/ROCm/MIOpen/issues/414) | closed | discussion | ctest race condition when using with --verbose option |
| [pull_request #415](https://github.com/ROCm/MIOpen/pull/415) | merged | patch not collected | [fix] Context configuration in GetWorkSpaceSize |
| [issue #418](https://github.com/ROCm/MIOpen/issues/418) | closed | discussion | [gemm_v2.cpp] dummy_memset may corrupt input data |
| [pull_request #423](https://github.com/ROCm/MIOpen/pull/423) | merged | patch not collected | workaround iGEMM failures in MIOpen Staging Report 86 |
| [issue #427](https://github.com/ROCm/MIOpen/issues/427) | closed | discussion | Solver generic_search fail: ConvHipImplicitGemmBwdDataV1R1Xdlops and ConvHipImplicitGemmForwardV4R4Xdlops |
| [issue #436](https://github.com/ROCm/MIOpen/issues/436) | closed | discussion | Memory exception on virtual address 0x7f863d000, node id 1 : Page not present |
| [issue #437](https://github.com/ROCm/MIOpen/issues/437) | closed | discussion | ConvHipImplicitGemmV4R1WrW failure on MI60 |
| [pull_request #440](https://github.com/ROCm/MIOpen/pull/440) | merged | patch not collected | Fixed vector load length calculation in the ConvHipImplicitGemmV4R1WrW solver |
| [pull_request #445](https://github.com/ROCm/MIOpen/pull/445) | merged | patch not collected | Fix components typo |
| [issue #449](https://github.com/ROCm/MIOpen/issues/449) | closed | discussion | Failure in ConvOclBwdWrW53 in GCC release all test |
| [pull_request #457](https://github.com/ROCm/MIOpen/pull/457) | merged | patch not collected | [Workaround] Disable bwd v1r1 xdlops due to compiler issues |
| [issue #461](https://github.com/ROCm/MIOpen/issues/461) | closed | discussion | iGemm Bwd V4R1 xdlops - build failure |
| [pull_request #463](https://github.com/ROCm/MIOpen/pull/463) | merged | patch not collected | [igemm]fix bwd-data-v1r1 bug that call GetGemmSize() of a wrong solver |
| [issue #464](https://github.com/ROCm/MIOpen/issues/464) | closed | discussion | Disable iGEMM for some gfx803 architectures. |
| [pull_request #466](https://github.com/ROCm/MIOpen/pull/466) | merged | patch not collected | Fixed EuristicInit function in BwdDataV4R1Xdlops solver |
| [issue #469](https://github.com/ROCm/MIOpen/issues/469) | closed | discussion | Potentially wrong offset calculation in the use of buffer intrinsic |
| [pull_request #474](https://github.com/ROCm/MIOpen/pull/474) | merged | patch not collected | [BN] Update kernel to stabilize variance calculation. |
| [pull_request #478](https://github.com/ROCm/MIOpen/pull/478) | merged | patch not collected | Workaround for SWDEV-253606 |
| [issue #479](https://github.com/ROCm/MIOpen/issues/479) | closed | discussion | Variant 4 intermittently fails in ctests and frameworks |
| [issue #484](https://github.com/ROCm/MIOpen/issues/484) | closed | discussion | v_mac in gfx10 architectures not supported |
| [issue #494](https://github.com/ROCm/MIOpen/issues/494) | closed | discussion | Failing configs in MIOpen |
| [pull_request #497](https://github.com/ROCm/MIOpen/pull/497) | merged | patch not collected | Add ConvHipImplicitGemmForwardV4R4Xdlops_Padded_Gemm in solver list |
| [pull_request #501](https://github.com/ROCm/MIOpen/pull/501) | merged | patch not collected | Enlarge tuning range of ConvHipImplicitGemmWrwV4R4Xdlops |
| [pull_request #510](https://github.com/ROCm/MIOpen/pull/510) | merged | patch not collected | fix bug about wrw atomic add |
| [pull_request #515](https://github.com/ROCm/MIOpen/pull/515) | merged | patch not collected | Fix "Workaround for SWDEV-255735" (PR 505) |
| [issue #519](https://github.com/ROCm/MIOpen/issues/519) | closed | discussion | Fwd gemm is crashing with int8 and group_count > 1 |
| [pull_request #522](https://github.com/ROCm/MIOpen/pull/522) | closed | patch not collected | Igemm v4r5 fast tuning fix |
| [pull_request #527](https://github.com/ROCm/MIOpen/pull/527) | merged | patch not collected | Fix for huge pooling workspace (library) and for huge tensors (driver) |
| [pull_request #529](https://github.com/ROCm/MIOpen/pull/529) | merged | patch not collected | [COMGR] OCL builds: fix for sram-ecc feature for gfx900 |
| [pull_request #530](https://github.com/ROCm/MIOpen/pull/530) | merged | patch not collected | revise int8 conv test validation check based on latest conv host |
| [pull_request #531](https://github.com/ROCm/MIOpen/pull/531) | merged | patch not collected | [igemm]fix issue 427(don't drop small kpack*kperblock for all cases) |
| [issue #532](https://github.com/ROCm/MIOpen/issues/532) | closed | discussion | ConvAsmBwdWrW3x3 has precision issues with some PerformanceConfigs |
| [pull_request #533](https://github.com/ROCm/MIOpen/pull/533) | merged | patch not collected | Fix for distinct compile/evaluate  |
| [pull_request #534](https://github.com/ROCm/MIOpen/pull/534) | merged | patch not collected | [WORKAROUND] Disable ConvAsmBwdWrW3x3 for stride >= 2 && gfx9 |
| [pull_request #536](https://github.com/ROCm/MIOpen/pull/536) | merged | patch not collected | [COMGR] Disable unnecesssary assembler detection |
| [pull_request #537](https://github.com/ROCm/MIOpen/pull/537) | closed | patch not collected | [rocm-3.9.x] Added missing checks for new iGemm solvers so they obey the ASM & HIP kernel on/off controls. |
| [pull_request #538](https://github.com/ROCm/MIOpen/pull/538) | merged | patch not collected | Added missing checks for new iGemm solvers so they obey the ASM & HIP kernel on/off controls. |
| [pull_request #539](https://github.com/ROCm/MIOpen/pull/539) | merged | patch not collected | [rocm-3.10.x-staging] Fix for: W/A: disable ConvAsmBwdWrW3x3 for stride >= 2 && gfx9 |
| [issue #540](https://github.com/ROCm/MIOpen/issues/540) | closed | discussion | ConvAsmImplicitGemmGTCDynamicWrwXdlops memory access fault |
| [pull_request #542](https://github.com/ROCm/MIOpen/pull/542) | closed | patch not collected | fix bug in gemmn per  block check for solver ConvAsmImplicitGemmGTCDynamicWrwXdlops  |
| [issue #546](https://github.com/ROCm/MIOpen/issues/546) | closed | discussion | iGEMM v4r5 contains a divide by zero hazard |
| [pull_request #547](https://github.com/ROCm/MIOpen/pull/547) | merged | patch not collected | Fixed iGemm v4r5 tuning |
| [pull_request #554](https://github.com/ROCm/MIOpen/pull/554) | merged | patch not collected | Remove dummy_memset for rocblas timing |
| [pull_request #555](https://github.com/ROCm/MIOpen/pull/555) | merged | patch not collected | Follow up to PR#343: Fix problem description Get*Size() |
| [issue #557](https://github.com/ROCm/MIOpen/issues/557) | closed | discussion | gfx1030 not work properly when using buffer instructions |
| [issue #559](https://github.com/ROCm/MIOpen/issues/559) | closed | discussion | ConvOclBwdWrW53 fails on gfx10 |
| [issue #560](https://github.com/ROCm/MIOpen/issues/560) | closed | discussion | Tracking changes requested in merged PR #307 |
| [pull_request #563](https://github.com/ROCm/MIOpen/pull/563) | closed | patch not collected | [igemm] fix xdlop wrw padding kernel |
| [pull_request #566](https://github.com/ROCm/MIOpen/pull/566) | merged | patch not collected | fix nan while training by conditionally clear input gradient tensor before launch bwd kernel |
| [pull_request #567](https://github.com/ROCm/MIOpen/pull/567) | merged | patch not collected | Fft invoker minor fix |
| [pull_request #568](https://github.com/ROCm/MIOpen/pull/568) | merged | patch not collected | Fix ConvHipImplicitGemmWrwV4R4Xdlops_Padded_Gemm performance parameter calculation issue |
| [pull_request #569](https://github.com/ROCm/MIOpen/pull/569) | merged | patch not collected | Fix db index and query |
| [issue #575](https://github.com/ROCm/MIOpen/issues/575) | closed | discussion | igemm v4r1 bwd computation fail when stride=3 |
| [pull_request #576](https://github.com/ROCm/MIOpen/pull/576) | closed | patch not collected | [rocm-3.10.x] add bwd upsampling clear check |
| [issue #579](https://github.com/ROCm/MIOpen/issues/579) | closed | discussion | Mem access fault for kernel: MIOpenCvBwdWrW_rdc |
| [pull_request #580](https://github.com/ROCm/MIOpen/pull/580) | merged | patch not collected | Compile only env var check fix |
| [issue #581](https://github.com/ROCm/MIOpen/issues/581) | closed | discussion | ConvBinWinogradRxSf2x3: Incorrect values in System perf-db |
| [issue #592](https://github.com/ROCm/MIOpen/issues/592) | closed | discussion | Is it OK to run HIP kernels with OpenCL backend? |
| [pull_request #594](https://github.com/ROCm/MIOpen/pull/594) | merged | patch not collected | fix MP_winograd warning |
| [pull_request #595](https://github.com/ROCm/MIOpen/pull/595) | merged | patch not collected | Remove wrong error message in HIP-iGEMM |
| [issue #598](https://github.com/ROCm/MIOpen/issues/598) | closed | discussion | iGEMM tuning failure on gfx908 |
| [issue #600](https://github.com/ROCm/MIOpen/issues/600) | closed | discussion | Backward Convolution Weights failed. |
| [pull_request #601](https://github.com/ROCm/MIOpen/pull/601) | closed | patch not collected | [igemm]fix tuning paramter of spare(issue 598) |
| [pull_request #602](https://github.com/ROCm/MIOpen/pull/602) | merged | patch not collected | [COv4] Fix code object v4 support |
| [issue #603](https://github.com/ROCm/MIOpen/issues/603) | closed | discussion | Implicit GEMM compile time bug |
| [pull_request #604](https://github.com/ROCm/MIOpen/pull/604) | closed | patch not collected | Fix iGEMM wrw v4r4 tuning failure on gfx908 |
| [pull_request #605](https://github.com/ROCm/MIOpen/pull/605) | merged | patch not collected | Fix iGEMM wrw v4r4 tuning failure on gfx908 |
| [pull_request #607](https://github.com/ROCm/MIOpen/pull/607) | merged | patch not collected | Disable AsmConv1x1U for gfx8 to resolve #135 |
| [pull_request #617](https://github.com/ROCm/MIOpen/pull/617) | merged | patch not collected | Fix kernel hit miss |
| [pull_request #623](https://github.com/ROCm/MIOpen/pull/623) | merged | patch not collected | Backoff in SQLite and WAL journal mode |
| [pull_request #627](https://github.com/ROCm/MIOpen/pull/627) | merged | patch not collected | [COMGR] Fixes for HIP PCH |
| [pull_request #634](https://github.com/ROCm/MIOpen/pull/634) | merged | patch not collected | Adding batchnorm fix for GFX1030 |
| [issue #636](https://github.com/ROCm/MIOpen/issues/636) | closed | discussion | [hip-igemm] bwd v4r1 computation fail on this miopenDriver config |
| [issue #639](https://github.com/ROCm/MIOpen/issues/639) | closed | discussion | potential immediate bwd crash |
| [pull_request #641](https://github.com/ROCm/MIOpen/pull/641) | merged | patch not collected | Fix potential bwd immediate crash by add missing setStream() call to context |
| [pull_request #642](https://github.com/ROCm/MIOpen/pull/642) | merged | patch not collected | Removed ConvOclDirectFwd3x3 |
| [pull_request #643](https://github.com/ROCm/MIOpen/pull/643) | merged | patch not collected | ConvAsm3x3U: limit i/o buffers to 4GiB |
| [pull_request #644](https://github.com/ROCm/MIOpen/pull/644) | merged | patch not collected | [igemm]fix tuning paramter of spare(issue 598 and issue 636) |
| [pull_request #645](https://github.com/ROCm/MIOpen/pull/645) | closed | patch not collected | [iGemmFix] Disabled the igemm_bwd v4r1_xdlops solver due to a convergence issue with ResNet50v1.5 |
| [issue #648](https://github.com/ROCm/MIOpen/issues/648) | closed | discussion | dynamic igemm not applicable for many cases |
| [pull_request #649](https://github.com/ROCm/MIOpen/pull/649) | closed | patch not collected | merge test_conv_igemm_dynamic_small into test_conv_igemm_dynamic |
| [issue #650](https://github.com/ROCm/MIOpen/issues/650) | closed | discussion | llvm.amdgcn.buffer.atomic.fadd.f32 Intrinsic has incorrect return type |
| [pull_request #657](https://github.com/ROCm/MIOpen/pull/657) | merged | patch not collected | [iGemm] Workaround a tuning issue of non-xdlops gemm |
| [issue #659](https://github.com/ROCm/MIOpen/issues/659) | closed | discussion | [gfx900][gfx906][igemm] non-xdlops failed when isa scratch |
| [issue #666](https://github.com/ROCm/MIOpen/issues/666) | closed | discussion | [cmake][OCL BE] "HIP compiler flags" are missing some options. |
| [pull_request #671](https://github.com/ROCm/MIOpen/pull/671) | merged | patch not collected | fix issue 650 for develop |
| [pull_request #673](https://github.com/ROCm/MIOpen/pull/673) | merged | patch not collected | fix issue 650 for rocm-4.0.1 |
| [issue #675](https://github.com/ROCm/MIOpen/issues/675) | closed | discussion | Purge corrupt Perf Db entries |
| [pull_request #679](https://github.com/ROCm/MIOpen/pull/679) | closed | patch not collected | Fix wrong cmd of clang-offload-bundler |
| [issue #683](https://github.com/ROCm/MIOpen/issues/683) | closed | discussion | Memory fault with ConvBiasActivAsm1x1U on ROCm 3.10 |
| [issue #684](https://github.com/ROCm/MIOpen/issues/684) | closed | discussion | #674 breaks MIOpen for ROCm 4.0 release. |
| [issue #689](https://github.com/ROCm/MIOpen/issues/689) | closed | discussion | Errors observed in ROCm Tensorflow docker when installing latest develop |
| [pull_request #690](https://github.com/ROCm/MIOpen/pull/690) | merged | patch not collected | [HOTFIX][TargetID] Unblock MIOpen for ROCm 4.0 and 4.0.1 RC. Possibility for unblock for mainline. |
| [pull_request #695](https://github.com/ROCm/MIOpen/pull/695) | merged | patch not collected | Fixed invalid compilation params for fused ConvBiasActivAsm1x1U |
| [issue #703](https://github.com/ROCm/MIOpen/issues/703) | closed | discussion | [OCL BE] #674 breaks miopenCreateWithStream() |
| [pull_request #705](https://github.com/ROCm/MIOpen/pull/705) | merged | patch not collected | [HOTFIX] Fix miopenCreateWithStream for OCL BE (issue 703) |
| [issue #706](https://github.com/ROCm/MIOpen/issues/706) | closed | discussion | gfx10: fusion not supported |
| [pull_request #711](https://github.com/ROCm/MIOpen/pull/711) | merged | patch not collected | [Fusions] Selection of fused asm 1x1 kernel restricted to appropriate targets. |
| [pull_request #714](https://github.com/ROCm/MIOpen/pull/714) | merged | patch not collected | [OCL BE] Fix ROCM 4.0 build warnings. [COMGR] Use OpenCL 1.2 |
| [issue #717](https://github.com/ROCm/MIOpen/issues/717) | closed | discussion | Performce of miopenFindConvolutionForwardAlgorithm bad when input is small |
| [issue #723](https://github.com/ROCm/MIOpen/issues/723) | closed | discussion | [GEMM] dummy_memset() is ridiculously slow |
| [pull_request #730](https://github.com/ROCm/MIOpen/pull/730) | merged | patch not collected | Batchnorm fix for disabling ASM code |
| [issue #732](https://github.com/ROCm/MIOpen/issues/732) | closed | discussion | BZ2_bzBuffToBuffCompress throws err |
| [pull_request #734](https://github.com/ROCm/MIOpen/pull/734) | merged | patch not collected | [NFC][MIOpenDriver] Fix build warnings with ROCm 4.0 |
| [pull_request #736](https://github.com/ROCm/MIOpen/pull/736) | merged | patch not collected | [OCL BE] Fix: Restore llvm-specific HIP build options to reclaim GPU performance. |
| [pull_request #740](https://github.com/ROCm/MIOpen/pull/740) | merged | patch not collected | Add missing amdhsa directive for Conv_Winograd_v21_1_2 metadata |
| [pull_request #741](https://github.com/ROCm/MIOpen/pull/741) | merged | patch not collected | Remove outdated (and now wrong & harmful) workaround for apple |
| [issue #743](https://github.com/ROCm/MIOpen/issues/743) | closed | discussion | Observe config failures in convolution |
| [pull_request #746](https://github.com/ROCm/MIOpen/pull/746) | merged | patch not collected | [HOTFIX][4.1.x] Lower logging level from Warning to Info for incorrect PerfConfigs loaded from db |
| [pull_request #753](https://github.com/ROCm/MIOpen/pull/753) | merged | patch not collected | [HOTFIX] Do not reserve xnack mask SGPR in the 3x3 asm kernel. |
| [pull_request #758](https://github.com/ROCm/MIOpen/pull/758) | merged | patch not collected | [Jenkinsfile] Fix path for clinfo when ROCm >= 3.7 |
| [pull_request #762](https://github.com/ROCm/MIOpen/pull/762) | merged | patch not collected | Reverting Batchnorm implementation vector processing changes |
| [pull_request #772](https://github.com/ROCm/MIOpen/pull/772) | merged | patch not collected | Adding Winograd v21 fused |
| [pull_request #777](https://github.com/ROCm/MIOpen/pull/777) | merged | patch not collected | [WORKAROUND][HOTFIX][ROCm3.7] Fix memory access fault in MIOpenGEMM |
| [pull_request #778](https://github.com/ROCm/MIOpen/pull/778) | merged | patch not collected | [CI][WORKAROUND][tests][ROCm3.7] W/A HIP compiler crash with MI100 |
| [pull_request #779](https://github.com/ROCm/MIOpen/pull/779) | merged | patch not collected | [CI][HOTFIX][Jenkinsfile] Fix "Packages" stage for hip-clang docker |
| [pull_request #780](https://github.com/ROCm/MIOpen/pull/780) | merged | patch not collected | [Fix] test_handle_test failure on gfx1030 |
| [pull_request #782](https://github.com/ROCm/MIOpen/pull/782) | closed | patch not collected | [Fix] driver doesn't recognize base argument "--help" |
| [pull_request #792](https://github.com/ROCm/MIOpen/pull/792) | merged | patch not collected | Fix scale initials in lrn driver (SWDEV-274378) |
| [pull_request #794](https://github.com/ROCm/MIOpen/pull/794) | merged | patch not collected | Adapt "hipv4" fix for unbundler for ROCm 4.1 RC3 |
| [issue #804](https://github.com/ROCm/MIOpen/issues/804) | closed | discussion | really, can we fix the typo of `EuristicInit`? |
| [pull_request #809](https://github.com/ROCm/MIOpen/pull/809) | merged | patch not collected | Winograd & Direct Asm convolution fixes for gfx90a (#809) |
| [pull_request #814](https://github.com/ROCm/MIOpen/pull/814) | merged | patch not collected | [Jenkinsfile] Fix & refactor build/install directory handling. Rework test for BUILD_DEV. |
| [issue #826](https://github.com/ROCm/MIOpen/issues/826) | closed | discussion | [PR Testing][Conv Stability] Numerical stability testing (NaN and Inf) |
| [pull_request #832](https://github.com/ROCm/MIOpen/pull/832) | merged | patch not collected | [HOTFIX][COMGR] TargetId support (SWDEV-279172) |
| [issue #833](https://github.com/ROCm/MIOpen/issues/833) | closed | discussion | [COMGR][MI100][HIP kernels] llvm.amdgcn.buffer.atomic.fadd.f32 does not work with ROCm 4.1 and newer. |
| [pull_request #834](https://github.com/ROCm/MIOpen/pull/834) | merged | patch not collected | [ROCm3.7...4.0][MI100][HIP compiler] W/A for correctness problems in PerformanceImplicitGemmForwardV4R4Xdlops_Padded_Gemm due to compiler issue. |
| [issue #839](https://github.com/ROCm/MIOpen/issues/839) | closed | discussion | MiOpen hangs or seg-fault when batachsize > 2 |
| [pull_request #843](https://github.com/ROCm/MIOpen/pull/843) | merged | patch not collected | [rocm-4.2.x][HOTFIX][WORKAROUND][OCL] Disable MIOpenGEMM for failing configs. Backup GEMM with Naive Direct Solvers for Immediate Fallback. |
| [pull_request #844](https://github.com/ROCm/MIOpen/pull/844) | merged | patch not collected | [COMGR][MI100] Fix passing the CK_AMD_BUFFER_ATOMIC_FADD_RETURNS_FLOAT macro (SWDEV-280049) |
| [issue #846](https://github.com/ROCm/MIOpen/issues/846) | closed | discussion | [GEMM][Conv3d]GemmFwdRest: Memory access fault |
| [issue #847](https://github.com/ROCm/MIOpen/issues/847) | closed | discussion | NCDHW = {1,640,320,320,100} => "src/tensor.cpp:68: Invalid strides. Strides must be greater than 0" |
| [pull_request #849](https://github.com/ROCm/MIOpen/pull/849) | merged | patch not collected | Fix issue 846 - Make GEMM Fwd/Bwd solvers non-applicable when MAX_MEM_ALLOC_SZ exceeded |
| [issue #856](https://github.com/ROCm/MIOpen/issues/856) | closed | discussion | [Testing][Bug]Testing is stuck, boost can't be download |
| [pull_request #858](https://github.com/ROCm/MIOpen/pull/858) | merged | patch not collected | [HOTFIX] Made kernel sources inlined as multiple files (full fix for SWDEV-281476) |
| [issue #873](https://github.com/ROCm/MIOpen/issues/873) | closed | discussion | [test/ctc] Code quality: undefined-behavior |
| [pull_request #886](https://github.com/ROCm/MIOpen/pull/886) | merged | patch not collected | [CTC] Fix undefined behavior |
| [pull_request #887](https://github.com/ROCm/MIOpen/pull/887) | merged | patch not collected | [OCL] Fix build error when MIOpenGEMM is not used |
| [pull_request #888](https://github.com/ROCm/MIOpen/pull/888) | merged | patch not collected | Direct Asm 1x1 stride2 fixes for gfx90a |
| [issue #890](https://github.com/ROCm/MIOpen/issues/890) | closed | discussion | [test_immed_conv2d][OCL][half] Failed: GEMM execution failure |
| [pull_request #891](https://github.com/ROCm/MIOpen/pull/891) | merged | patch not collected | [OCL][FP16] Fix: Disable GEMM/MIOpenGEMM. [Immediate Mode] Always use Naive Direct in Fallback. |
| [pull_request #893](https://github.com/ROCm/MIOpen/pull/893) | merged | patch not collected | [COMGR] Fix UB: reference binding to null pointer of type 'char' |
| [issue #894](https://github.com/ROCm/MIOpen/issues/894) | closed | discussion | [test_conv2d][half] ConvOclDirectFwd1x1 fails verification |
| [issue #895](https://github.com/ROCm/MIOpen/issues/895) | closed | discussion | Unable to launch kernel "MIOPEN_DEBUG_CONV_DIRECT_ASM_5X10U2V2" |
| [pull_request #899](https://github.com/ROCm/MIOpen/pull/899) | merged | patch not collected | [HOTFIX][CI][ROCm 3.7] Fix typo in PR 834 |
| [issue #904](https://github.com/ROCm/MIOpen/issues/904) | closed | discussion | ConvolutionDescriptor::IsWinograd3x3SupportedAndFast() must obey MIOPEN_DEBUG_FIND_ONLY_SOLVER |
| [pull_request #909](https://github.com/ROCm/MIOpen/pull/909) | merged | patch not collected | [HOTFIX] Fix build error due to missing `Miir.h` when MIOPEN_USE_MLIR=0 and MLIR library is not available |
| [pull_request #911](https://github.com/ROCm/MIOpen/pull/911) | merged | patch not collected | resolve Nan issue when using tf - SWDEV-285232 |
| [pull_request #914](https://github.com/ROCm/MIOpen/pull/914) | merged | patch not collected | Use FP32 scaling factors in ReduceTensor, regardless of the tensor data type (SWDEV-284921). |
| [issue #915](https://github.com/ROCm/MIOpen/issues/915) | closed | discussion | [OCL][BatchNorm] Verification failed |
| [pull_request #916](https://github.com/ROCm/MIOpen/pull/916) | merged | patch not collected | Fix batchnorm precision |
| [issue #917](https://github.com/ROCm/MIOpen/issues/917) | closed | discussion | [iGemm][test_conv2d][gfx908][half] Verification failed |
| [pull_request #921](https://github.com/ROCm/MIOpen/pull/921) | closed | patch not collected | Fix miminum requirements boost package download |
| [issue #930](https://github.com/ROCm/MIOpen/issues/930) | closed | discussion | Add regression tests for the fix merged from PR 911 |
| [pull_request #931](https://github.com/ROCm/MIOpen/pull/931) | merged | patch not collected | Fix .max_flat_workgroup_size (SWDEV-277901, SWDEV-286069) |
| [pull_request #933](https://github.com/ROCm/MIOpen/pull/933) | merged | patch not collected | Fix restrictions for vecload condition (iGemm v4r1 Bwd, 1x1) |
| [issue #936](https://github.com/ROCm/MIOpen/issues/936) | closed | discussion | [iGemmfwd][test_conv2d][gfx906][half] Verification failed |
| [issue #938](https://github.com/ROCm/MIOpen/issues/938) | closed | discussion | Failure - Install Dependency |
| [issue #942](https://github.com/ROCm/MIOpen/issues/942) | closed | discussion | [MIOPENTENSIL][GemmWrw1x1][test_conv3d] Verification failed |
| [issue #943](https://github.com/ROCm/MIOpen/issues/943) | closed | discussion | Incorrect Ctest settings |
| [pull_request #944](https://github.com/ROCm/MIOpen/pull/944) | merged | patch not collected | [TESTS] Detect all failures of custom tests (issue #943) |
| [issue #946](https://github.com/ROCm/MIOpen/issues/946) | closed | discussion | Numerous verification failures of ConvAsmImplicitGemmGTCDynamicWrwXdlops |
| [pull_request #947](https://github.com/ROCm/MIOpen/pull/947) | merged | patch not collected | [HOTFIX][WORKAROUND] Disable ConvAsmImplicitGemmGTCDynamicWrwXdlops for FP16 |
| [pull_request #949](https://github.com/ROCm/MIOpen/pull/949) | merged | patch not collected | Restrict workaround for SWDEV-286774 for FP16 only. Fix MIOPEN_DEBUG_FIND_ONLY_SOLVER in test_conv_igemm_dynamic* tests  |
| [pull_request #950](https://github.com/ROCm/MIOpen/pull/950) | merged | patch not collected | [TESTS] Fix for PR #775. Disable xdlops for non gfx908. Refactor add_custom_tests |
| [pull_request #951](https://github.com/ROCm/MIOpen/pull/951) | merged | patch not collected | [MI100][Dynamic Asm iGemm WrW] Fix kernel selection error for c or k padding cases with single batch, remove W/A for issue 946 |
| [pull_request #952](https://github.com/ROCm/MIOpen/pull/952) | merged | patch not collected | Fix NCHW bwd asm igemm solver. Remove WORKAROUND_SWDEV_286774. |
| [pull_request #953](https://github.com/ROCm/MIOpen/pull/953) | merged | patch not collected | Fix missing padding of the transformed 2d-src and 1d-dst tensors in Generic-Tensor Reduction (SWDEV-284291) |
| [issue #954](https://github.com/ROCm/MIOpen/issues/954) | closed | discussion | [TESTS] Incorrect test cases in test_conv_igemm_dynamic_xdlops_fwd |
| [pull_request #956](https://github.com/ROCm/MIOpen/pull/956) | merged | patch not collected | Fix fp16 precision issue in ConvOclDirectFwd1x1 |
| [issue #962](https://github.com/ROCm/MIOpen/issues/962) | closed | discussion | Error: Too many open files |
| [pull_request #963](https://github.com/ROCm/MIOpen/pull/963) | merged | patch not collected | [HOTFIX] Made kernel includes inlined as multiple files (fix for SWDEV-284637) |
| [issue #965](https://github.com/ROCm/MIOpen/issues/965) | closed | discussion | MIOpenDriver - Build Failure on 2.11.0 |
| [pull_request #968](https://github.com/ROCm/MIOpen/pull/968) | merged | patch not collected | Fix: Explicitly remove temp dirs (avoid leftovers when the user's app exits abnormally) |
| [pull_request #971](https://github.com/ROCm/MIOpen/pull/971) | merged | patch not collected | Fix for tidy failures when branch name contains 'hpp' |
| [pull_request #974](https://github.com/ROCm/MIOpen/pull/974) | merged | patch not collected | Adding missing test vectors which caused failures (partial fix for SWDEV-291891) |
| [pull_request #981](https://github.com/ROCm/MIOpen/pull/981) | merged | patch not collected | Remove W/A for SWDEV-225285 |
| [pull_request #982](https://github.com/ROCm/MIOpen/pull/982) | merged | patch not collected | [MI100]fix issue 980-fix kernel selection logic for k-padding cases |
| [pull_request #983](https://github.com/ROCm/MIOpen/pull/983) | merged | patch not collected | Fix code object building issue due to "$<LINK_LANGUAGE:CXX>" and "SHELL:" |
| [pull_request #987](https://github.com/ROCm/MIOpen/pull/987) | merged | patch not collected | [HOTFIX] Fix bug ConvHipImplicitGemmBwdDataV4R1Xdlops (SWDEV-291202) |
| [issue #988](https://github.com/ROCm/MIOpen/issues/988) | closed | discussion | ConvOclDirectFwd1x1: correctness error with "-y 1 -x 1 -n 64 -c 160 -H 73 -W 73 -k 64 -p 0 -q 0" |
| [pull_request #989](https://github.com/ROCm/MIOpen/pull/989) | merged | patch not collected | [HOTFIX] Remove duplicated group divide when calculation k per group (SWDEV-291574) |
| [issue #990](https://github.com/ROCm/MIOpen/issues/990) | closed | discussion | [Fp16][MI100] ConvAsmImplicitGemmGTCDynamicWrwXdlops: "Running kernel failed:  Invalid Kernel Args" |
| [pull_request #991](https://github.com/ROCm/MIOpen/pull/991) | merged | patch not collected | [TESTS][FP16][WORKAROUND] Fix test_conv_igemm_dynamic_xdlops* and test_regression_half_vega. W/A for #995 and #996 |
| [issue #992](https://github.com/ROCm/MIOpen/issues/992) | closed | discussion | Add regression tests for #987 |
| [issue #993](https://github.com/ROCm/MIOpen/issues/993) | closed | discussion | Add regression tests for #989 |
| [issue #995](https://github.com/ROCm/MIOpen/issues/995) | closed | discussion | [TESTS][Fp16][MI100] Incorrect test case in test_conv_igemm_dynamic_xdlops_bwd and wrw |
| [issue #996](https://github.com/ROCm/MIOpen/issues/996) | closed | discussion | [MI100][Fp16] ConvAsmImplicitGemmGTCDynamicWrwXdlops fails validation |
| [pull_request #997](https://github.com/ROCm/MIOpen/pull/997) | merged | patch not collected | [TESTS] Add regression test for SWDEV-291202 |
| [issue #999](https://github.com/ROCm/MIOpen/issues/999) | closed | discussion | [Vega20][Fp32] ConvAsmImplicitGemmV4R1DynamicWrw fails validation |
| [pull_request #1000](https://github.com/ROCm/MIOpen/pull/1000) | merged | patch not collected | [MI100][FP16][ASM iGemm] Fix wrw's very small ho and wo error |
| [pull_request #1001](https://github.com/ROCm/MIOpen/pull/1001) | merged | patch not collected | [vega][fp32]fix vega asm igemmwrw kernel selection bug |
| [pull_request #1002](https://github.com/ROCm/MIOpen/pull/1002) | merged | patch not collected | Add regression test for issue 540 |
| [pull_request #1004](https://github.com/ROCm/MIOpen/pull/1004) | merged | patch not collected | [TESTS] Add regression tests for SWDEV-291574 |
| [issue #1006](https://github.com/ROCm/MIOpen/issues/1006) | closed | discussion | [find-db] Invalid GemmBwd1x1 records |
| [pull_request #1007](https://github.com/ROCm/MIOpen/pull/1007) | merged | patch not collected | [find-db] Fix invalid GemmBwd1x1 records. W/A for issue 1008 |
| [issue #1010](https://github.com/ROCm/MIOpen/issues/1010) | closed | discussion | ROCm miopenStatusInternalError /MIOpen/src/sqlite_db.cpp:109: open memvfs: unable to open database file |
| [pull_request #1011](https://github.com/ROCm/MIOpen/pull/1011) | merged | patch not collected | [Navi21] Fix kernel building error by removing __llvm_amdgcn_s_barrier (SWDEV-274384) |
| [issue #1012](https://github.com/ROCm/MIOpen/issues/1012) | closed | discussion | ConvAsmImplicitGemmGTCDynamicWrwXdlops: "FAILED ... oclkernel.hpp:109: Error setting argument #19 to kernel" |
| [pull_request #1021](https://github.com/ROCm/MIOpen/pull/1021) | merged | patch not collected | [HOTFIX] Fix incorrect registration of ActivFwdSolver1 due to desync between #1017 and #967 |
| [issue #1025](https://github.com/ROCm/MIOpen/issues/1025) | closed | discussion | [Jenkinsfile] MLIR is not tested on gfx908. |
| [pull_request #1027](https://github.com/ROCm/MIOpen/pull/1027) | merged | patch not collected | [TESTS][MI100][MLIR] Fix issue #1025 MLIR is not tested on gfx908 |
| [issue #1028](https://github.com/ROCm/MIOpen/issues/1028) | closed | discussion | [Fusion] Failed to get Convolution Forward solution with filter 1x1 |
| [pull_request #1029](https://github.com/ROCm/MIOpen/pull/1029) | merged | patch not collected | Fix fusions asm1x1 supported arch |
| [pull_request #1032](https://github.com/ROCm/MIOpen/pull/1032) | merged | patch not collected | Fix: Remove 1x1 applicable from OclDirectFused |
| [pull_request #1040](https://github.com/ROCm/MIOpen/pull/1040) | merged | patch not collected | [ASM iGEMM][NHWC] Fix for potential Memory Access Fault or NaN result (added v_flag missed during merging) |
| [pull_request #1045](https://github.com/ROCm/MIOpen/pull/1045) | merged | patch not collected | [asm iGemm][MI100] Reverted #1048 and fixed changes introduced in #982 (part 2/2 of the real fix for SWDEV-295434) |
| [pull_request #1046](https://github.com/ROCm/MIOpen/pull/1046) | merged | patch not collected | [HOTFIX][WORKAROUND] Revert #916 -- W/A for FP32 SSD convergency issue (SWDEV-293780), partial W/A for FP16 SSD issue (model explosion in SWDEV-295434) |
| [issue #1047](https://github.com/ROCm/MIOpen/issues/1047) | closed | discussion | Revert #1046 and fix BN changes introduced in #916 (real fix for SWDEV-293780 and part 1/2 of the real fix for SWDEV-295434) |
| [pull_request #1048](https://github.com/ROCm/MIOpen/pull/1048) | merged | patch not collected | [HOTFIX][WORKAROUND] Revert #982 -- partial W/A for FP16 SSD issue (memory access fault in SWDEV-295434) |
| [issue #1049](https://github.com/ROCm/MIOpen/issues/1049) | closed | discussion | Revert #1048 and fix changes introduced in #982 (part 2/2 of the real fix for SWDEV-295434) |
| [pull_request #1055](https://github.com/ROCm/MIOpen/pull/1055) | merged | patch not collected | [NFC] Fix missing parenthesis in LOG_SCOPE_TIME macro |
| [issue #1061](https://github.com/ROCm/MIOpen/issues/1061) | closed | discussion | Error on CI builds with status code 8 |
| [issue #1062](https://github.com/ROCm/MIOpen/issues/1062) | closed | discussion | [MLIR] Improve MLIR solvers IsApplicable() performance |
| [issue #1063](https://github.com/ROCm/MIOpen/issues/1063) | closed | discussion | [gfx908] test_conv_for_implicit_gemm verification failed |
| [issue #1064](https://github.com/ROCm/MIOpen/issues/1064) | closed | discussion | [gfx908] test_dropout failed without info |
| [pull_request #1065](https://github.com/ROCm/MIOpen/pull/1065) | merged | patch not collected | [Navi21][HOTFIX] Fix kernel build issues introduced in PR #1037 |
| [pull_request #1068](https://github.com/ROCm/MIOpen/pull/1068) | merged | patch not collected | [MI100][TESTS] Fix issue 995 and 954: add some fp16 only test cases for asm igemm wrw/fwd nchw and remove W/A |
| [pull_request #1072](https://github.com/ROCm/MIOpen/pull/1072) | merged | patch not collected | [Driver] Fix LogCmdRedux() for double reduction |
| [issue #1073](https://github.com/ROCm/MIOpen/issues/1073) | closed | discussion | [Doc] make clean does not remove all generated files in doc/src |
| [issue #1074](https://github.com/ROCm/MIOpen/issues/1074) | closed | discussion | [Doc] Proper documentation is generated only after second make doc |
| [pull_request #1081](https://github.com/ROCm/MIOpen/pull/1081) | merged | patch not collected | [NOGPU] Fix #1080 enable MIOpen builds on GPU-less |
| [pull_request #1084](https://github.com/ROCm/MIOpen/pull/1084) | merged | patch not collected | [ArchLinux][GCC-11][OCL] Add missing limits header fix #1083 |
| [issue #1085](https://github.com/ROCm/MIOpen/issues/1085) | closed | discussion | [MLIR] Address precision concerns in xdlops, wrw algorithm |
| [pull_request #1090](https://github.com/ROCm/MIOpen/pull/1090) | merged | patch not collected | Fix the timing for reduction kernels |
| [pull_request #1100](https://github.com/ROCm/MIOpen/pull/1100) | merged | patch not collected | [typo]fix typo in ctest is_anabled->is_enabled |
| [pull_request #1104](https://github.com/ROCm/MIOpen/pull/1104) | merged | patch not collected | [MLIR] Implementing WRW invoker setting zero to weights with atomic add insn |
| [issue #1109](https://github.com/ROCm/MIOpen/issues/1109) | closed | discussion | BatchNorm backward with mode spatial seems incorrect |
| [pull_request #1110](https://github.com/ROCm/MIOpen/pull/1110) | merged | patch not collected | [WORKAROUND][gfx90a] W/A for assembly errors in Winograd. [Feature][TESTS] Support for GFX90A_ENABLED/DISABLED. |
| [pull_request #1111](https://github.com/ROCm/MIOpen/pull/1111) | merged | patch not collected | Some cppcheck fixes |
| [issue #1112](https://github.com/ROCm/MIOpen/issues/1112) | closed | discussion | [Navi21][OpenCL] Stability issues of FP32 test_soft_max |
| [pull_request #1116](https://github.com/ROCm/MIOpen/pull/1116) | merged | patch not collected | [SWDEV-300279][MSRCHA-140] Batchnorm backward convergence fix |
| [issue #1119](https://github.com/ROCm/MIOpen/issues/1119) | closed | discussion | [post-merge review] PR 1116, Batchnorm backward convergence fix |
| [issue #1123](https://github.com/ROCm/MIOpen/issues/1123) | closed | discussion | Dynamic reduction GPU access fault |
| [issue #1124](https://github.com/ROCm/MIOpen/issues/1124) | closed | discussion | GPU access fault running dynamic reduction |
| [pull_request #1125](https://github.com/ROCm/MIOpen/pull/1125) | merged | patch not collected | [CI] Upgrade to ROCm 4.3.1 [WORKAROUND] Disable dynamic reduction by default for HIP backend && ROCm 4.3 |
| [pull_request #1127](https://github.com/ROCm/MIOpen/pull/1127) | merged | patch not collected | [WORKAROUND] Fix W/A in PR #1125 that disables dynamic reduction by default for HIP backend && ROCm 4.3 |
| [pull_request #1129](https://github.com/ROCm/MIOpen/pull/1129) | merged | patch not collected | [CI][Test] Fix #1128: reduce number of cases in test_dropout |
| [issue #1130](https://github.com/ROCm/MIOpen/issues/1130) | closed | discussion | test_pooling2d fails fairly persistently and stuck with Fp32 Hip All Install gfx1030 stage |
| [pull_request #1131](https://github.com/ROCm/MIOpen/pull/1131) | merged | patch not collected | Fix the dynamic reduction GPU Memory Acccess failure with double on ROCM 4.3  |
| [issue #1134](https://github.com/ROCm/MIOpen/issues/1134) | closed | discussion | miopentensile fails in GemmWrw1x1_stride1 solver path in vega20/gfx90a |
| [pull_request #1137](https://github.com/ROCm/MIOpen/pull/1137) | merged | patch not collected | [NHWC][asm igemm][GFX908][GFX90a] fix fwd kernel that have computation error in small cyx case |
| [issue #1141](https://github.com/ROCm/MIOpen/issues/1141) | closed | discussion | [Navi21][HIP] test_pooling2d and other unit tests are failing |
| [pull_request #1143](https://github.com/ROCm/MIOpen/pull/1143) | merged | patch not collected | [Test][CI] Fix #1064 #1095 remove work arounds for test_dropout |
| [issue #1144](https://github.com/ROCm/MIOpen/issues/1144) | closed | discussion | miopentensile path failure in fp16 |
| [pull_request #1145](https://github.com/ROCm/MIOpen/pull/1145) | merged | patch not collected | Fixed missing checkNumericsOutput in bnorm forward |
| [pull_request #1151](https://github.com/ROCm/MIOpen/pull/1151) | merged | patch not collected | [Doc] Proper documentation generating and cleaning |
| [pull_request #1156](https://github.com/ROCm/MIOpen/pull/1156) | merged | patch not collected | [Enhancements] Several bugfixes  and refactoring of dynamic generic reduction  |
| [pull_request #1162](https://github.com/ROCm/MIOpen/pull/1162) | merged | patch not collected | [CI] HOTFIX: Support Ubuntu 20.04. Fix: evaluate TARGET param in 'when' before entering agent. Syntax fixes/workarounds. |
| [issue #1167](https://github.com/ROCm/MIOpen/issues/1167) | closed | discussion | Properly fix W/A from #240, commit 661308bd7 - [test_conv_for_implicit_gemm] Disable config that fails often. |
| [pull_request #1168](https://github.com/ROCm/MIOpen/pull/1168) | merged | patch not collected | [CI][Navi21] add back gfx1030 nodes for CI, partial fix #1148 |
| [issue #1177](https://github.com/ROCm/MIOpen/issues/1177) | closed | discussion | Properly fix W/A from #240, commit ea710fe - The "Forward Inference RNN vanilla" sub-test fails too often |
| [issue #1178](https://github.com/ROCm/MIOpen/issues/1178) | closed | discussion | Properly fix W/A from #240, commit a019ef7 - [test_sqlite_perfdb] Reduce amount of work. |
| [issue #1180](https://github.com/ROCm/MIOpen/issues/1180) | closed | discussion | Properly fix W/A from #240, commit 9899bdd - [test_ctc] Disabled some tests that fail on Jenkins from time to time. |
| [issue #1181](https://github.com/ROCm/MIOpen/issues/1181) | closed | discussion | Properly fix W/A from #240, commit a983655 - [test_conv_group] Disabled WrW configs that fail during "Full long tests" |
| [issue #1185](https://github.com/ROCm/MIOpen/issues/1185) | closed | discussion | FAILED: filesystem::recursive_directory_iterator increment error: No such file or directory |
| [issue #1188](https://github.com/ROCm/MIOpen/issues/1188) | closed | discussion | [MI100][FP16] ConvHipImplicitGemmBwdDataV4R1Xdlops verification issues |
| [issue #1189](https://github.com/ROCm/MIOpen/issues/1189) | closed | discussion | [MI100][FP16] ConvHipImplicitGemmForwardV4R4Xdlops verification issue |
| [pull_request #1194](https://github.com/ROCm/MIOpen/pull/1194) | merged | patch not collected | [CI] Fix: Add datatype for the new 'Fp32 Hip All gfx90a Xnack+' stage |
| [issue #1206](https://github.com/ROCm/MIOpen/issues/1206) | closed | discussion | [MI100][FP32] ConvHipImplicitGemmBwdDataV4R1Xdlops verficiation failure (SWDEV-305815) |
| [pull_request #1212](https://github.com/ROCm/MIOpen/pull/1212) | merged | patch not collected | [perf-db] Fix: Pruned invalid records. [CI] Added perf-db validation test.  |
| [issue #1223](https://github.com/ROCm/MIOpen/issues/1223) | closed | discussion | Excessive number of file handles opened and held onto during Tuning |
| [pull_request #1232](https://github.com/ROCm/MIOpen/pull/1232) | merged | patch not collected | [COMGR+PCH] Fix: 'naive_conv.cpp:26:10: fatal error: 'hip/hip_fp16.h' file not found' |
| [pull_request #1246](https://github.com/ROCm/MIOpen/pull/1246) | merged | patch not collected | [HOTFIX][tests] Fix handling of MLIR_ENABLED/DISABLED |
| [pull_request #1255](https://github.com/ROCm/MIOpen/pull/1255) | merged | patch not collected | [Navi21] Fix for Winograd. [All targets] Winograd `v21_1_2` -> `v21_2_3` update. |
| [pull_request #1262](https://github.com/ROCm/MIOpen/pull/1262) | merged | patch not collected | [BugFix] CBAInfer verification |
| [issue #1263](https://github.com/ROCm/MIOpen/issues/1263) | closed | discussion | Fused FP16 `miopenGcnAsmConv1x1U` verification issue |
| [pull_request #1264](https://github.com/ROCm/MIOpen/pull/1264) | merged | patch not collected | Fix HIP builds for the upcoming HIP compiler (SWDEV-310166) |
| [pull_request #1265](https://github.com/ROCm/MIOpen/pull/1265) | merged | patch not collected | Guard hip header for COMGR PCH |
| [issue #1266](https://github.com/ROCm/MIOpen/issues/1266) | closed | discussion | [TESTS] Add/fix tests for batched transpose |
| [pull_request #1273](https://github.com/ROCm/MIOpen/pull/1273) | merged | patch not collected | [HIP][COMGR] Abstain from COMGR by default for HIP backend (revert #1253). Add regression test for issue-internal #4 |
| [pull_request #1275](https://github.com/ROCm/MIOpen/pull/1275) | merged | patch not collected | [gfx90a][tuning] Fix build errors during tuning in Direct conv1x1 kernels |
| [pull_request #1278](https://github.com/ROCm/MIOpen/pull/1278) | merged | patch not collected | [HOTFIX] Fix issue: Custom tests that do not have MLIR_ENABLED are disabled by default |
| [pull_request #1279](https://github.com/ROCm/MIOpen/pull/1279) | merged | patch not collected | [gfx90a]Fix an issue in the Asm IGEMM dynamic solvers Perf Config |
| [issue #1297](https://github.com/ROCm/MIOpen/issues/1297) | closed | discussion | [iGemm] Some ConvHipImplicitGemm* solvers have very slow IsApplicable(): 5000...10000 us |
| [issue #1317](https://github.com/ROCm/MIOpen/issues/1317) | closed | discussion |  [OCL][MI100][MI200] iGemm ASM GTC XDLOPS failures with OCL backend (Staging 95b58f72f) |
| [issue #1319](https://github.com/ROCm/MIOpen/issues/1319) | closed | discussion | HIP/ASM Naive solver ignore debug ENV |
| [pull_request #1320](https://github.com/ROCm/MIOpen/pull/1320) | merged | patch not collected | [HOTFIX][gfx90a][FP16] Disable ConvCkIgemmFwdV6r1DlopsNchw when "ALT FP16" kernel is required |
| [pull_request #1323](https://github.com/ROCm/MIOpen/pull/1323) | merged | patch not collected | Fix: Use `use_hip_kernels` and `use_asm_kernels` in Naive convolution Solvers |
| [pull_request #1324](https://github.com/ROCm/MIOpen/pull/1324) | merged | patch not collected | [NCHW][SWDEV-312112] fix local buffer alignment bug on transpose+nhwc kernel's solver |
| [pull_request #1327](https://github.com/ROCm/MIOpen/pull/1327) | merged | patch not collected | [OCL][MI100][MI200] Fix iGemm ASM GTC XDLOPS failures with OCL backend (Staging 95b58f72f) (#1317) and Implement abstraction for multi-buffer workspace (#1326)  |
| [pull_request #1332](https://github.com/ROCm/MIOpen/pull/1332) | merged | patch not collected | [TESTS][OCL][MI100][MI200] Fix OpenCL Full tests to run on MI100/200 |
| [pull_request #1333](https://github.com/ROCm/MIOpen/pull/1333) | closed | patch not collected | [tests] Fix the most of the tests to return well defined 0 on success. |
| [issue #1334](https://github.com/ROCm/MIOpen/issues/1334) | closed | discussion | [Navi21] test_activation quietly fails |
| [pull_request #1336](https://github.com/ROCm/MIOpen/pull/1336) | merged | patch not collected | [HOTFIX][Navi21][SWDEV-292187] Use WAVE64 mode for all OpenCL kernels. Add FP16 test. Narrow W/A for #1148. |
| [pull_request #1340](https://github.com/ROCm/MIOpen/pull/1340) | merged | patch not collected | [NFC][addkernels] Fix compiler warnings [-Wreserved-identifier] |
| [issue #1343](https://github.com/ROCm/MIOpen/issues/1343) | closed | discussion | [Find Db] 3d convolutions with NCHW layout |
| [pull_request #1345](https://github.com/ROCm/MIOpen/pull/1345) | merged | patch not collected | [ROCm4.5] Fix: Use `use_hip_kernels` and `use_asm_kernels` in Naive convolution Solvers |
| [pull_request #1346](https://github.com/ROCm/MIOpen/pull/1346) | merged | patch not collected | [NFC][solvers] Fix compiler warnings [-Wreserved-identifier] |
| [issue #1349](https://github.com/ROCm/MIOpen/issues/1349) | closed | discussion | [MI200][NCHW][SWDEV-312112] The find-db NCHW records for ConvAsmImplicitGemmGTCDynamic*XdlopsNHWC must be updated |
| [issue #1351](https://github.com/ROCm/MIOpen/issues/1351) | closed | discussion | WORKAROUND_ISSUE_1317 must disable `test_regression_opencl_float_mi100` |
| [pull_request #1352](https://github.com/ROCm/MIOpen/pull/1352) | merged | patch not collected | [tests] Disable test_regression_opencl_float_mi100 if WORKAROUND_ISSUE_1317 is set. |
| [pull_request #1360](https://github.com/ROCm/MIOpen/pull/1360) | merged | patch not collected | [WORKAROUND][COMGR] W/A for issue 1359: Use hipModuleLoad with interim file instead of hipModuleLoadData. By-product: Better names for tempfiles. |
| [pull_request #1361](https://github.com/ROCm/MIOpen/pull/1361) | merged | patch not collected | Fix for PR 1221. After tuning, remove benchmarked Programs only (related to: SWDEV-304151) |
| [issue #1374](https://github.com/ROCm/MIOpen/issues/1374) | closed | discussion | [Kernel] Compilation error of conv3x3.s |
| [pull_request #1375](https://github.com/ROCm/MIOpen/pull/1375) | merged | patch not collected | [BUG] Resolve the compilation error of conv3x3.s |
| [pull_request #1380](https://github.com/ROCm/MIOpen/pull/1380) | merged | patch not collected | [host code]fix a host static for loop bug |
| [pull_request #1386](https://github.com/ROCm/MIOpen/pull/1386) | merged | patch not collected | [Navi21] Fixing Batchnorm backward precision issues by adjusting workgroup size (SWDEV-292187, SWDEV-319919) |
| [pull_request #1388](https://github.com/ROCm/MIOpen/pull/1388) | merged | patch not collected | [5.0][Navi21] Fixing Batchnorm backward precision issues by adjusting workgroup size (SWDEV-292187, SWDEV-319919) |
| [pull_request #1395](https://github.com/ROCm/MIOpen/pull/1395) | merged | patch not collected | Revert incorrect change to `ConvBiasActivAsm1x1U` solver search method |
| [pull_request #1396](https://github.com/ROCm/MIOpen/pull/1396) | merged | patch not collected | [Release][5.0] Revert incorrect change to ConvBiasActivAsm1x1U solver search method |
| [pull_request #1397](https://github.com/ROCm/MIOpen/pull/1397) | merged | patch not collected | [Jenkins] Fix "clang-format" stage |
| [pull_request #1400](https://github.com/ROCm/MIOpen/pull/1400) | merged | patch not collected | [Quality] Fix verify error with NaNs and Infs - IEEE-754 comparison rule |
| [pull_request #1402](https://github.com/ROCm/MIOpen/pull/1402) | merged | patch not collected | [SWDEV-274378][LRN] Fix in local response normalization layer to synchronize local memory access within workgroup |
| [pull_request #1404](https://github.com/ROCm/MIOpen/pull/1404) | merged | patch not collected | [5.0][Navi21][COMGR][OpenCL] Fixed: Disabled enforcing of wavefrontsize=64 for OCL on COMGR path. |
| [pull_request #1406](https://github.com/ROCm/MIOpen/pull/1406) | merged | patch not collected | [NFC] Fix typo: workspce -> workspace. |
| [pull_request #1407](https://github.com/ROCm/MIOpen/pull/1407) | merged | patch not collected | [Navi21][COMGR][OpenCL] Disabled wavefrontsize=64 for OCL on COMGR path. [Quality] Fixed build warnings with ROCm mainline. [CK][NFC] Some simplification. |
| [pull_request #1408](https://github.com/ROCm/MIOpen/pull/1408) | merged | patch not collected | [Quality] Fix more verify error with NaNs and Inf |
| [pull_request #1409](https://github.com/ROCm/MIOpen/pull/1409) | merged | patch not collected | [SWDEV-321331] Fix ONNX runtime unit tests for reductions |
| [issue #1410](https://github.com/ROCm/MIOpen/issues/1410) | closed | discussion | [tests] `test_reduce_test --D 1024 30528` fails |
| [pull_request #1415](https://github.com/ROCm/MIOpen/pull/1415) | merged | patch not collected | [Tests] add test_reduce_test and follow up PR #1409 |
| [pull_request #1418](https://github.com/ROCm/MIOpen/pull/1418) | merged | patch not collected | [tensor reorder] fix indentation warning |
| [pull_request #1420](https://github.com/ROCm/MIOpen/pull/1420) | merged | patch not collected | fix a bug in order.hpp for passing ocl debug+codecov |
| [pull_request #1421](https://github.com/ROCm/MIOpen/pull/1421) | merged | patch not collected | fix bug in order.hpp to satisfy cpp11 standard |
| [pull_request #1422](https://github.com/ROCm/MIOpen/pull/1422) | merged | patch not collected | fix format: add a new line |
| [issue #1423](https://github.com/ROCm/MIOpen/issues/1423) | closed | discussion | [Tests][Navi21][fp16] added test_reduce_test from #1415 still fails with nan |
| [issue #1429](https://github.com/ROCm/MIOpen/issues/1429) | closed | discussion | [90a][db][question]Did database log the wrong workspace size? |
| [pull_request #1435](https://github.com/ROCm/MIOpen/pull/1435) | merged | patch not collected | [mlir] Adding heuristic init request to perfdb |
| [pull_request #1436](https://github.com/ROCm/MIOpen/pull/1436) | merged | patch not collected | [Navi21][W/A] Reduction issue due to inconsistent warpSize between different HIP kernel building methods |
| [issue #1442](https://github.com/ROCm/MIOpen/issues/1442) | closed | discussion | [BN] checkNumericsInput is called with nullptr |
| [pull_request #1453](https://github.com/ROCm/MIOpen/pull/1453) | merged | patch not collected | [HOTFIX] fix miopen.h clang-format-10 |
| [issue #1456](https://github.com/ROCm/MIOpen/issues/1456) | closed | discussion | Network build stage fails in clang call with segfault |
| [issue #1460](https://github.com/ROCm/MIOpen/issues/1460) | closed | discussion | [bug][gfx908] 1x1 convolution failure passing from MIOpen to rocBLAS |
| [pull_request #1464](https://github.com/ROCm/MIOpen/pull/1464) | closed | patch not collected | [Tuning][MI200] regression patching swdev 326970 part1 |
| [pull_request #1466](https://github.com/ROCm/MIOpen/pull/1466) | closed | patch not collected | [Tuning][MI200] regression patching swdev 326970 part2 |
| [issue #1472](https://github.com/ROCm/MIOpen/issues/1472) | closed | discussion | [MLIR] tuning search space is different when `MIOPEN_COMPILE_PARALLEL_LEVEL=1` |
| [pull_request #1475](https://github.com/ROCm/MIOpen/pull/1475) | merged | patch not collected | [BN] Fixed numeric checks for valid nullptr buffers |
| [pull_request #1490](https://github.com/ROCm/MIOpen/pull/1490) | closed | patch not collected | Fix Headers for Boost v1.78+ |
| [pull_request #1496](https://github.com/ROCm/MIOpen/pull/1496) | merged | patch not collected | [Bug fix][SWDEV-329914] fix stride compute bug in asm igemm bwd fwd and wrw |
| [pull_request #1497](https://github.com/ROCm/MIOpen/pull/1497) | closed | patch not collected | Fix stride compute error for asm igemm solver |
| [pull_request #1498](https://github.com/ROCm/MIOpen/pull/1498) | merged | patch not collected | [Bug fix] Passing "--weight" flag to filter_dims. |
| [pull_request #1499](https://github.com/ROCm/MIOpen/pull/1499) | merged | patch not collected | [ROCm5.1.x][Bug fix][SWDEV-329914] fix stride compute bug in asm igemm bwd fwd and wrw |
| [pull_request #1505](https://github.com/ROCm/MIOpen/pull/1505) | merged | patch not collected | [MLIR] Querying all sub-kernels applicability |
| [pull_request #1509](https://github.com/ROCm/MIOpen/pull/1509) | merged | patch not collected | Fix Warning - Update rocBLAS re-org PATH |
| [issue #1537](https://github.com/ROCm/MIOpen/issues/1537) | closed | discussion | tensor_ops.cpp does not build with debug switch on |
| [pull_request #1538](https://github.com/ROCm/MIOpen/pull/1538) | merged | patch not collected | [Tuning][MI100] FP32 perf regression fix |
| [issue #1549](https://github.com/ROCm/MIOpen/issues/1549) | closed | discussion | Batch norm failure on gfx908 |
| [issue #1554](https://github.com/ROCm/MIOpen/issues/1554) | closed | discussion | GemmFwdRest kernel runs 2561 times and yield wrong kernel execution time |
| [issue #1557](https://github.com/ROCm/MIOpen/issues/1557) | closed | discussion | [OpenCL] Several tests fail for OpenCL backend |
| [issue #1559](https://github.com/ROCm/MIOpen/issues/1559) | closed | discussion | [BUG][LRN][gfx90a] LRN output has incorrect sign |
| [pull_request #1561](https://github.com/ROCm/MIOpen/pull/1561) | merged | patch not collected | [#1537][#1557] Explicitly require MIOpenGEMM for OpenCL and Fix tensor_ops.cpp debug issue  |
| [pull_request #1562](https://github.com/ROCm/MIOpen/pull/1562) | merged | patch not collected | [LRN] fix incorrect sign in output |
| [issue #1564](https://github.com/ROCm/MIOpen/issues/1564) | closed | discussion | Conv Driver fails with default `vector_length` parameter |
| [issue #1565](https://github.com/ROCm/MIOpen/issues/1565) | closed | discussion | dpkg error installing MIOpen package |
| [issue #1566](https://github.com/ROCm/MIOpen/issues/1566) | closed | discussion | [GFX10] verification issues |
| [pull_request #1567](https://github.com/ROCm/MIOpen/pull/1567) | merged | patch not collected | [Hotfix][Issue 1564] Fix Conv Driver Failure with default vector_length parameter |
| [pull_request #1568](https://github.com/ROCm/MIOpen/pull/1568) | merged | patch not collected | [HotFix][Issue 1566][gfx10] fix verification issues |
| [pull_request #1573](https://github.com/ROCm/MIOpen/pull/1573) | merged | patch not collected | [MIOpenKernels] fix names for MIOpen precompiled kernels |
| [issue #1576](https://github.com/ROCm/MIOpen/issues/1576) | closed | discussion | Regression in direct naive gpu convolution caused false positive test breakages |
| [issue #1577](https://github.com/ROCm/MIOpen/issues/1577) | closed | discussion | [BUG][miopenOpTensor][gfx90a] Output is not correct when beta is 0 and C contains NANs |
| [pull_request #1578](https://github.com/ROCm/MIOpen/pull/1578) | merged | patch not collected | [HotFix][Issue 1576] Fix bwd conv gpu reference bug |
| [pull_request #1580](https://github.com/ROCm/MIOpen/pull/1580) | closed | patch not collected | [HotFix] fix macro guard issue in config.h.in |
| [issue #1586](https://github.com/ROCm/MIOpen/issues/1586) | closed | discussion | [BUG][miopenBatchNormalizationForwardTraining][GFX1011] MIOpen fails to compile inline asm for GFX1011 |
| [pull_request #1587](https://github.com/ROCm/MIOpen/pull/1587) | merged | patch not collected | [Tuning][MI100]  pdb duplication fix |
| [pull_request #1592](https://github.com/ROCm/MIOpen/pull/1592) | merged | patch not collected | [tests] Added regression test for #1576. Added possibility to use MIOpenDriver in tests. |
| [pull_request #1594](https://github.com/ROCm/MIOpen/pull/1594) | merged | patch not collected | [Enhancement] Fix potential issues in MT environments. Resolve warning and code clean ups. |
| [pull_request #1603](https://github.com/ROCm/MIOpen/pull/1603) | merged | patch not collected | [WORKAROUND] fix IsApplicable in BnBwdTrainingSpatial solver |
| [issue #1613](https://github.com/ROCm/MIOpen/issues/1613) | closed | discussion | [BUG][GFX1030] Random Memory access faults on gfx1030. |
| [pull_request #1616](https://github.com/ROCm/MIOpen/pull/1616) | merged | patch not collected | [SWDEV-330460][WORKAROUND][gfx90a][FP32] disable ConvAsmBwdWrw3x3 for numerical stability |
| [issue #1621](https://github.com/ROCm/MIOpen/issues/1621) | closed | discussion | [BUG][GFX1030] GemmFwdRest: memory access fault |
| [issue #1641](https://github.com/ROCm/MIOpen/issues/1641) | closed | discussion | [Redo #1612] Fix make doc issues if all rst are converted to md |
| [issue #1642](https://github.com/ROCm/MIOpen/issues/1642) | closed | discussion | [Tensorflow] observed kernel_tests:pool_test_gpu failure after #1296 |
| [pull_request #1643](https://github.com/ROCm/MIOpen/pull/1643) | merged | patch not collected | [tests][Navi21][BN] Leftover of #1386 - add regression tests |
| [pull_request #1644](https://github.com/ROCm/MIOpen/pull/1644) | merged | patch not collected | [BugFix] MIOpenIm2d2Col.cl kernel: fix address calculation |
| [issue #1647](https://github.com/ROCm/MIOpen/issues/1647) | closed | discussion | [driver][pool] #1313 is missing fixes in Pooling_logging_cmd(). |
| [issue #1648](https://github.com/ROCm/MIOpen/issues/1648) | closed | discussion | [BUG] compile errors with HIPRTC |
| [pull_request #1649](https://github.com/ROCm/MIOpen/pull/1649) | merged | patch not collected | [Tests][Enhancement] Fix pooling command printing |
| [issue #1653](https://github.com/ROCm/MIOpen/issues/1653) | closed | discussion | Issue related to changes in PR [API] NCHWc tensor layout support #1532 |
| [pull_request #1657](https://github.com/ROCm/MIOpen/pull/1657) | merged | patch not collected | [Driver][Hotfix] Issue 1653, Inappropriate Host API usage  |
| [pull_request #1659](https://github.com/ROCm/MIOpen/pull/1659) | merged | patch not collected | [SWDEV-345750] Fix Tensorflow pooling test failure |
| [issue #1660](https://github.com/ROCm/MIOpen/issues/1660) | closed | discussion | [pooling][3d] Regressions after #1381 (Pooling trasposed forward solvers and transposed solver core) |
| [issue #1661](https://github.com/ROCm/MIOpen/issues/1661) | closed | discussion | [BUG] Incorrect result of GetElementSize |
| [pull_request #1667](https://github.com/ROCm/MIOpen/pull/1667) | closed | patch not collected | [Doc][NFC] Fix typo in readme content |
| [pull_request #1668](https://github.com/ROCm/MIOpen/pull/1668) | merged | patch not collected | [Enhancements] Remove invalid entries from all perf dbs |
| [issue #1670](https://github.com/ROCm/MIOpen/issues/1670) | closed | discussion | [pooling][2d] Asymmetric configs fail validation when padding != 0x0 |
| [pull_request #1671](https://github.com/ROCm/MIOpen/pull/1671) | merged | patch not collected | [tests][pooling][2d] Added asymmetric tests (regression test for #1642) and W/A for #1670. [tests][general] Added support for multiple datasets. |
| [issue #1674](https://github.com/ROCm/MIOpen/issues/1674) | closed | discussion | [gfx1030][FP16][ROCm5.2] test_lrn_test failure due to hipRTC issue |
| [pull_request #1676](https://github.com/ROCm/MIOpen/pull/1676) | closed | patch not collected | Fix jenkins |
| [pull_request #1679](https://github.com/ROCm/MIOpen/pull/1679) | merged | patch not collected | [TensorDescriptor][BugFix] Change vectorLength datatype to std::size_t |
| [issue #1681](https://github.com/ROCm/MIOpen/issues/1681) | closed | discussion | Performance drops after PR #1634 |
| [pull_request #1682](https://github.com/ROCm/MIOpen/pull/1682) | merged | patch not collected | [WORKAROUND][HOTFIX] W/A for #1681, "Performance drops after PR #1634" |
| [pull_request #1692](https://github.com/ROCm/MIOpen/pull/1692) | merged | patch not collected | Composable kernels integration & Small Fix in GEMM Solver |
| [issue #1705](https://github.com/ROCm/MIOpen/issues/1705) | closed | discussion | [MI200][Reduction] Fails when all dimensions of a destination tensor are 1 |
| [pull_request #1727](https://github.com/ROCm/MIOpen/pull/1727) | closed | patch not collected | [bg/LWPMIOPEN-40] : Dump out inpput/output and weights tensor when a NaN/Inf occurs in Convolution |
| [pull_request #1728](https://github.com/ROCm/MIOpen/pull/1728) | merged | patch not collected | [NFC] Fix file encoding (UTF-8 -> ANSI) |
| [pull_request #1729](https://github.com/ROCm/MIOpen/pull/1729) | merged | patch not collected | [tests] Fix for DEV builds. Fix testing on 16GB GPUs. |
| [issue #1731](https://github.com/ROCm/MIOpen/issues/1731) | closed | discussion | MIOpen using clang-14 fails 4 tests: "invalid HSA metadata", 1  |
| [pull_request #1734](https://github.com/ROCm/MIOpen/pull/1734) | merged | patch not collected | [HotFix] Fix build issues with #1732 and #1733 |
| [pull_request #1735](https://github.com/ROCm/MIOpen/pull/1735) | merged | patch not collected | [Proactive][Fix][Performance] Winograd applicability for WrW direction |
| [pull_request #1736](https://github.com/ROCm/MIOpen/pull/1736) | merged | patch not collected | [HotFix] Post merge fix for ConvolutionContext/Problem Split |
| [pull_request #1737](https://github.com/ROCm/MIOpen/pull/1737) | merged | patch not collected | [CK] Fix Composable Kernel dependency building and Enable by default |
| [issue #1738](https://github.com/ROCm/MIOpen/issues/1738) | closed | discussion | `ConvCkIgemmFwdV6r1DlopsNchw` should not be marked Dynamic in MIOpen |
| [pull_request #1743](https://github.com/ROCm/MIOpen/pull/1743) | closed | patch not collected | [CI] fix dockerfile for Ubuntu 20.04 support |
| [pull_request #1744](https://github.com/ROCm/MIOpen/pull/1744) | merged | patch not collected | [CI] fix dockerfile for Ubuntu 20.04 support |
| [issue #1745](https://github.com/ROCm/MIOpen/issues/1745) | closed | discussion | [CI] Task to remove workaround with ROCm 5.3 |
| [pull_request #1747](https://github.com/ROCm/MIOpen/pull/1747) | merged | patch not collected | Full blown fix for PR #1681 "Performance drops after PR 1634" |
| [pull_request #1752](https://github.com/ROCm/MIOpen/pull/1752) | merged | patch not collected | bg/LWPMIOPEN-40 :  Dump out input/output and weights tensor when a NaN/Inf occurs in Convolution |
| [issue #1753](https://github.com/ROCm/MIOpen/issues/1753) | closed | discussion | [debug] Overriding of tuning values does not work |
| [pull_request #1759](https://github.com/ROCm/MIOpen/pull/1759) | merged | patch not collected | [HotFix] Fix MIOpen dependencies build issues and sync CK version |
| [issue #1764](https://github.com/ROCm/MIOpen/issues/1764) | closed | discussion | [gfx1030][ROCM 5.2.3][rocm-arch]MIOpen(HIP): Error [Do] 'amd_comgr_do_action(kind, handle, in.GetHandle(), out.GetHandle())' AMD_COMGR_ACTION_COMPILE_SOURCE_TO_BC: ERROR (1) |
| [issue #1766](https://github.com/ROCm/MIOpen/issues/1766) | closed | discussion | `miopen::checkNumericsInput` does not detect nan for data type `bfloat16` in OpenCL |
| [issue #1769](https://github.com/ROCm/MIOpen/issues/1769) | closed | discussion | CU check from solvers causes fail during compile step |
| [issue #1770](https://github.com/ROCm/MIOpen/issues/1770) | closed | discussion | MI100 produces incorrect results in Stable Diffusion inference |
| [pull_request #1776](https://github.com/ROCm/MIOpen/pull/1776) | closed | patch not collected | ConvBinWinoRxS GetSolverDbId naming fix |
| [pull_request #1778](https://github.com/ROCm/MIOpen/pull/1778) | merged | patch not collected | Fix for GetPerfCfgParams call |
| [pull_request #1785](https://github.com/ROCm/MIOpen/pull/1785) | merged | patch not collected | handle.hpp: fix include guard name |
| [issue #1787](https://github.com/ROCm/MIOpen/issues/1787) | closed | discussion | [gfx908][ROCm 5.3][SWDEV-353150] Soft hang with test_miopendriver_big_tensor |
| [pull_request #1788](https://github.com/ROCm/MIOpen/pull/1788) | closed | patch not collected | [Find2.0] Fix direction for transpose convolution |
| [pull_request #1791](https://github.com/ROCm/MIOpen/pull/1791) | merged | patch not collected | Fixed find 2.0 to work correctly with transposed convolution |
| [pull_request #1792](https://github.com/ROCm/MIOpen/pull/1792) | merged | patch not collected | [Solvers] ConvWinograd3x3MultipassWrW: fix implicit conversion |
| [issue #1800](https://github.com/ROCm/MIOpen/issues/1800) | closed | discussion | [Find2.0][MIGraphX] Quant Convolution fails with Find 2.0 |
| [pull_request #1810](https://github.com/ROCm/MIOpen/pull/1810) | merged | patch not collected | Perf DB cleanup + Fin pdb verification fix |
| [pull_request #1816](https://github.com/ROCm/MIOpen/pull/1816) | merged | patch not collected | [Workaround] bug in the llvm::msgpack when N is recognized as "false", a boolean type instead of string type. |
| [pull_request #1828](https://github.com/ROCm/MIOpen/pull/1828) | merged | patch not collected | [Find2.0] Fix support for INT8 |
| [pull_request #1830](https://github.com/ROCm/MIOpen/pull/1830) | merged | patch not collected | [Workaround] bug in the llvm::msgpack when "n" and "y" are recognized as a boolean instead of a string.  |
| [pull_request #1840](https://github.com/ROCm/MIOpen/pull/1840) | merged | patch not collected | [tests] Added smoke tests for conv solvers (ConvAsm5x10u2v2f1 and more). Fix potential issue in ImplicitGemm tests. Some refactorings. |
| [pull_request #1844](https://github.com/ROCm/MIOpen/pull/1844) | merged | patch not collected | [docs] Fixed RNN datatype description plus more. [tests] Fix: Use test_convXd_find2 just like test_convXd. Removed MIOPENTENSILE. |
| [pull_request #1853](https://github.com/ROCm/MIOpen/pull/1853) | merged | patch not collected | [HotFix] Fix Tidy Issue bugprone-implicit-widening-of-multiplication-result |
| [pull_request #1861](https://github.com/ROCm/MIOpen/pull/1861) | merged | patch not collected | [tests] Fix test_activation and remove W/A for issue 1334. |
| [issue #1866](https://github.com/ROCm/MIOpen/issues/1866) | closed | discussion | [Find-2.0][SWDEV-366795] MIOpen Error of unknown type name “FLOAT” |
| [pull_request #1867](https://github.com/ROCm/MIOpen/pull/1867) | merged | patch not collected | [Find 2.0] Added missing SetupFloats call to miopenRunSolution |
| [issue #1871](https://github.com/ROCm/MIOpen/issues/1871) | closed | discussion | FFT precision issue with 5x5 stride 2 config |
| [pull_request #1872](https://github.com/ROCm/MIOpen/pull/1872) | merged | patch not collected | Fix for identifying LegacySolver |
| [pull_request #1879](https://github.com/ROCm/MIOpen/pull/1879) | merged | patch not collected | [DEBUG] Fix incorrect assert |
| [issue #1881](https://github.com/ROCm/MIOpen/issues/1881) | closed | discussion | Failing assert(x.size() == sizeof...(Ns)); in miopen::tien() |
| [pull_request #1884](https://github.com/ROCm/MIOpen/pull/1884) | merged | patch not collected | [HOTFIX][tests] Fixed defect in #1844 which results in omission of all custom tests |
| [pull_request #1893](https://github.com/ROCm/MIOpen/pull/1893) | merged | patch not collected | [Fix][tests] Use MIOPEN_USER_DB_PATH to prevent potential performance degradation after tests. |
| [issue #1902](https://github.com/ROCm/MIOpen/issues/1902) | closed | discussion | [Navi21] Correctness and other issues related to tuning in ConvAsmImplicitGemmGTCDynamicFwdDlopsNCHWC |
| [pull_request #1905](https://github.com/ROCm/MIOpen/pull/1905) | merged | patch not collected | [issue 1902] Correct NCHWc solver config validation check restrictions. |
| [pull_request #1906](https://github.com/ROCm/MIOpen/pull/1906) | merged | patch not collected | [tests] Added smoke tests for conv solvers (ConvAsmBwdWrW1x1 and more). Some fixes. |
| [pull_request #1907](https://github.com/ROCm/MIOpen/pull/1907) | merged | patch not collected | Fix the "deterministic" attribute in ConvHipImplicitGemmFwd/BwdXdlops |
| [issue #1908](https://github.com/ROCm/MIOpen/issues/1908) | closed | discussion | Fix or remove ConvMPBidirectWinograd[_xdlops] solvers |
| [pull_request #1911](https://github.com/ROCm/MIOpen/pull/1911) | closed | patch not collected | [tests] Added smoke tests for conv solvers (ConvAsmImplicitGemmV4R1DynamicFwd_1x1 and more). Some fixes. |
| [pull_request #1925](https://github.com/ROCm/MIOpen/pull/1925) | merged | patch not collected | [GFX11] Appropriate GFX10 workarounds and fixes reused for the new target. [GFX11][tests] Tests enabled.  |
| [pull_request #1929](https://github.com/ROCm/MIOpen/pull/1929) | merged | patch not collected | [SWDEV-366865] Add check for convolution API that all tensors are packed |
| [pull_request #1933](https://github.com/ROCm/MIOpen/pull/1933) | merged | patch not collected | [HOTFIX][MI200][FP16] Disabled ConvHipImplicitGemmBwdXdlops when FP16_ALT is requried |
| [issue #1934](https://github.com/ROCm/MIOpen/issues/1934) | closed | discussion | [tests] test_conv2d must flag failure when config is set incorrectly. |
| [pull_request #1935](https://github.com/ROCm/MIOpen/pull/1935) | merged | patch not collected | [SWDEV-375617] Fix 3d convolution Host API bug |
| [pull_request #1936](https://github.com/ROCm/MIOpen/pull/1936) | merged | patch not collected | Enable ConvHipImplicitGemmFwdXdlops for MI200 and hotfix for fp16_alt issue |
| [issue #1946](https://github.com/ROCm/MIOpen/issues/1946) | closed | discussion | Tensor layout NHWC bug when using test_conv2d and MIOpendriver |
| [pull_request #1948](https://github.com/ROCm/MIOpen/pull/1948) | merged | patch not collected | [HOTFIX] Fix COMGR build error with ROCm 4.4.x...5.2.x due to an issue in #1943 |
| [issue #1949](https://github.com/ROCm/MIOpen/issues/1949) | closed | discussion | [CK] Incorrect logging |
| [pull_request #1950](https://github.com/ROCm/MIOpen/pull/1950) | closed | patch not collected | [tests] Fix bug in weights tensor layout in solver test |
| [pull_request #1951](https://github.com/ROCm/MIOpen/pull/1951) | merged | patch not collected | [TensorDescriptor] Fix API description, add const for input data pointers |
| [issue #1952](https://github.com/ROCm/MIOpen/issues/1952) | closed | discussion | Default Value Mismatch for Driver Command Vs Problem Descriptor |
| [pull_request #1953](https://github.com/ROCm/MIOpen/pull/1953) | merged | patch not collected | [HotFix] Fix build warnings introduced by #1875 |
| [issue #1955](https://github.com/ROCm/MIOpen/issues/1955) | closed | discussion | Outdated sha256 hashes in requirements file. |
| [issue #1956](https://github.com/ROCm/MIOpen/issues/1956) | closed | discussion | MIOpendriver Config Failure: GemmBwdRest MIOpenCol2Im3d.cl |
| [pull_request #1957](https://github.com/ROCm/MIOpen/pull/1957) | merged | patch not collected | [ROCm 5.6] bump CK commit hash, fix a few deprecated, cmake, and Ubuntu 22.04 related warnings |
| [pull_request #1965](https://github.com/ROCm/MIOpen/pull/1965) | merged | patch not collected | [tests] Regression test for #1956. [debugging] Logging improvements. |
| [pull_request #1966](https://github.com/ROCm/MIOpen/pull/1966) | merged | patch not collected | [Fix issue #1956] use 64bit index in im2col3d.cl |
| [issue #1971](https://github.com/ROCm/MIOpen/issues/1971) | closed | discussion | [CK] UB when invoker of ConvHipImplicitGemmFwdXdlops is called |
| [pull_request #1972](https://github.com/ROCm/MIOpen/pull/1972) | merged | patch not collected | [HOTFIX][CK] Do not call solver member functions in Invokers of ConvHipImplicitGemmFwd/BwdXdlops |
| [pull_request #1978](https://github.com/ROCm/MIOpen/pull/1978) | merged | patch not collected | [W/A] disable group conv in asm igemm solver |
| [issue #1979](https://github.com/ROCm/MIOpen/issues/1979) | closed | discussion | [bug] found igemm solver does not support group conv |
| [pull_request #1981](https://github.com/ROCm/MIOpen/pull/1981) | merged | patch not collected | Fix non-optimal solver selection in the Fusion plan |
| [pull_request #1983](https://github.com/ROCm/MIOpen/pull/1983) | merged | patch not collected | [Driver] BN verification fixes/improvements |
| [pull_request #1986](https://github.com/ROCm/MIOpen/pull/1986) | merged | patch not collected | [DOC][NFC] Fix change log indentation |
| [pull_request #1990](https://github.com/ROCm/MIOpen/pull/1990) | merged | patch not collected | [ROCm 5.5] fix missing flag in conv_winoRxS_fused solver |
| [issue #1994](https://github.com/ROCm/MIOpen/issues/1994) | closed | discussion | [BUG] RuntimeError: miopenStatusUnknownError |
| [pull_request #1998](https://github.com/ROCm/MIOpen/pull/1998) | merged | patch not collected | [SWDEV-385188] Guard HIP tests to enable building on OpenCL  |
| [issue #2004](https://github.com/ROCm/MIOpen/issues/2004) | closed | discussion | [Bug][CK][Static Kernel][ConvHipImplicitGemmV4R1Fwd] Possible Overflow with Large Values of Channels |
| [issue #2008](https://github.com/ROCm/MIOpen/issues/2008) | closed | discussion | miopenSetNdTensorDescriptorWithLayout() should support NHWC |
| [pull_request #2011](https://github.com/ROCm/MIOpen/pull/2011) | merged | patch not collected | Fix for Issue 1992 |
| [pull_request #2019](https://github.com/ROCm/MIOpen/pull/2019) | merged | patch not collected | Fix padding calcutation |
| [pull_request #2022](https://github.com/ROCm/MIOpen/pull/2022) | merged | patch not collected | [bugfix] Perf DB updates for gfx908 and gfx90a |
| [issue #2024](https://github.com/ROCm/MIOpen/issues/2024) | closed | discussion | For some combinations bnorm giving in correct result |
| [pull_request #2027](https://github.com/ROCm/MIOpen/pull/2027) | merged | patch not collected | [GFX11] Fix Winograd kernel failure |
| [issue #2038](https://github.com/ROCm/MIOpen/issues/2038) | closed | discussion | Mismatch in `ConvHipImplicitGemmV4R1Fwd`  |
| [pull_request #2040](https://github.com/ROCm/MIOpen/pull/2040) | merged | patch not collected | CMakeList fix for backward compatibility  |
| [issue #2047](https://github.com/ROCm/MIOpen/issues/2047) | closed | discussion | MIOpenIm3d2Col stuck with ROCm update |
| [issue #2049](https://github.com/ROCm/MIOpen/issues/2049) | closed | discussion | limits file not found |
| [pull_request #2052](https://github.com/ROCm/MIOpen/pull/2052) | merged | patch not collected | Fix local_work_size for col2im/im2col and layout transposing kernels |
| [pull_request #2060](https://github.com/ROCm/MIOpen/pull/2060) | closed | patch not collected | Fixing the tip of develop build failure |
| [pull_request #2061](https://github.com/ROCm/MIOpen/pull/2061) | closed | patch not collected | [HotFix] Fix conflicts between #2033 and #2034 |
| [pull_request #2063](https://github.com/ROCm/MIOpen/pull/2063) | merged | patch not collected | [-Wdeprecated-copy-with-dtor] Fix deprecated copy with dtor |
| [pull_request #2084](https://github.com/ROCm/MIOpen/pull/2084) | merged | patch not collected | add applicability checks to fusion solver |
| [pull_request #2085](https://github.com/ROCm/MIOpen/pull/2085) | closed | patch not collected | perf fix rnn_fp16 |
| [pull_request #2086](https://github.com/ROCm/MIOpen/pull/2086) | merged | patch not collected | [LSTM] Perf fix for rnn_FP16 |
| [issue #2095](https://github.com/ROCm/MIOpen/issues/2095) | closed | discussion | [Julia] MIOpen crash on 2D convolution |
| [pull_request #2108](https://github.com/ROCm/MIOpen/pull/2108) | merged | patch not collected | Fix MIOPEN_ENABLE_SQLITE=Off |
| [issue #2109](https://github.com/ROCm/MIOpen/issues/2109) | closed | discussion | [pooling] FP16 precision issue (averaging mode) |
| [pull_request #2111](https://github.com/ROCm/MIOpen/pull/2111) | merged | patch not collected | Fixes for conv_asm perf config validity check. |
| [pull_request #2118](https://github.com/ROCm/MIOpen/pull/2118) | merged | patch not collected | [pooling] Fix FP16 precision issues (averaging mode) plus more |
| [pull_request #2127](https://github.com/ROCm/MIOpen/pull/2127) | closed | patch not collected | [tests][HotFix] Fix doc build issue in CI pipeline with #2053 |
| [pull_request #2128](https://github.com/ROCm/MIOpen/pull/2128) | merged | patch not collected | [tests][HotFix] Remove `doc` target after #2053 |
| [pull_request #2142](https://github.com/ROCm/MIOpen/pull/2142) | merged | patch not collected | Fix LSTM perf when stream is null |
| [pull_request #2149](https://github.com/ROCm/MIOpen/pull/2149) | closed | patch not collected | Unit test fix |
| [pull_request #2154](https://github.com/ROCm/MIOpen/pull/2154) | merged | patch not collected | fix Tuning fails for ResNet50  |
| [issue #2160](https://github.com/ROCm/MIOpen/issues/2160) | closed | discussion | [pooling][Forward][3D] FP16 precision issue (averaging modes) |
| [pull_request #2161](https://github.com/ROCm/MIOpen/pull/2161) | closed | patch not collected | tiny GettingStartedFusionAPI docs link fix |
| [pull_request #2163](https://github.com/ROCm/MIOpen/pull/2163) | merged | patch not collected | [pooling][forward][2D/3D] Naive implementation (#2110) plus more |
| [pull_request #2172](https://github.com/ROCm/MIOpen/pull/2172) | merged | patch not collected | tiny GettingStartedFusionAPI docs link fix |
| [issue #2173](https://github.com/ROCm/MIOpen/issues/2173) | closed | discussion | [MI200][MI100][MI300] UB of ConvHipImplicitGemmBwdXdlops |
| [pull_request #2183](https://github.com/ROCm/MIOpen/pull/2183) | merged | patch not collected | [ROCm 5.6][SWDEV-396317] cherry pick fix client tuning failures for ResNet50 (#2154) |
| [issue #2197](https://github.com/ROCm/MIOpen/issues/2197) | closed | discussion | Fix cadene model accuracy failure in CI  |
| [pull_request #2205](https://github.com/ROCm/MIOpen/pull/2205) | merged | patch not collected | Fixed a value being checked incorrectly |
| [pull_request #2210](https://github.com/ROCm/MIOpen/pull/2210) | merged | patch not collected | [-Wdeprecated-copy-with-dtor] Fix more deprecated copy with dtor |
| [pull_request #2218](https://github.com/ROCm/MIOpen/pull/2218) | merged | patch not collected | [Solvers] Fix GetBackwardPadW() and GetBackwardPadH() |
| [pull_request #2220](https://github.com/ROCm/MIOpen/pull/2220) | merged | patch not collected | [tests] Remove W/A for issues #874 and #1008. [Fix] Always unzip databases. |
| [issue #2226](https://github.com/ROCm/MIOpen/issues/2226) | closed | discussion | [gemm_v2] MIOpen API needs to change when int8x4 was removed in rocBLAS |
| [pull_request #2235](https://github.com/ROCm/MIOpen/pull/2235) | merged | patch not collected | Fix docker build issue with rbuild.ini |
| [pull_request #2240](https://github.com/ROCm/MIOpen/pull/2240) | merged | patch not collected | [HOTFIX] Fix PR #2213: gfx90a6e.HIP.fdb.txt -> gfx90a6e.HIP.fdb.txt.bz2 |
| [pull_request #2241](https://github.com/ROCm/MIOpen/pull/2241) | merged | patch not collected | bg/LWMIOPEN-189 : use DataInvokeParams for non-fused solver - fix tuning of legacy OCL solvers |
| [issue #2245](https://github.com/ROCm/MIOpen/issues/2245) | closed | discussion | Incorrectly setting gemm_k_global_splits in conv_asm_implicit_gemm_gtc_wrw_nhwc solver during database hit |
| [issue #2247](https://github.com/ROCm/MIOpen/issues/2247) | closed | discussion | Disable "SetTensor/CopyTensor" console logging. |
| [pull_request #2263](https://github.com/ROCm/MIOpen/pull/2263) | merged | patch not collected | [FIX SW 396203] check launch kernel grid size not beyond 32bit integer |
| [pull_request #2268](https://github.com/ROCm/MIOpen/pull/2268) | merged | patch not collected | [OCL] patch softmax issue |
| [issue #2270](https://github.com/ROCm/MIOpen/issues/2270) | closed | discussion | Issue with #2266 and fix within mainline |
| [pull_request #2276](https://github.com/ROCm/MIOpen/pull/2276) | merged | patch not collected | Fix CMake search for unzipper |
| [pull_request #2279](https://github.com/ROCm/MIOpen/pull/2279) | merged | patch not collected | Properly failing FindSoluions on exceptions |
| [pull_request #2281](https://github.com/ROCm/MIOpen/pull/2281) | merged | patch not collected | fix a bug in legacy fwd/bwd hip igemm solver. They didn't support group conv at all |
| [pull_request #2283](https://github.com/ROCm/MIOpen/pull/2283) | closed | patch not collected | fix ASM iGEMM applicability with datalayout |
| [issue #2284](https://github.com/ROCm/MIOpen/issues/2284) | closed | discussion | ConvHipImplicitGemmForwardV4R4Xdlops applicability with output channel number |
| [pull_request #2288](https://github.com/ROCm/MIOpen/pull/2288) | merged | patch not collected | fix missing DetectRocm() in FindSolutionsImpl(), where options = nullptr |
| [pull_request #2297](https://github.com/ROCm/MIOpen/pull/2297) | merged | patch not collected | [HOTFIX] Workaround for HIP iGEMM in buffer_load_max_length |
| [pull_request #2299](https://github.com/ROCm/MIOpen/pull/2299) | merged | patch not collected | fix test after removal of mlir from gfx908 kdb |
| [pull_request #2306](https://github.com/ROCm/MIOpen/pull/2306) | merged | patch not collected | [HotFix] Disable HIP iGEMM V6R1 DLOps Kernels |
| [issue #2314](https://github.com/ROCm/MIOpen/issues/2314) | closed | discussion | Op2dTensorLite doesn't handle the last element in some cases (OpTensor3d test failed) |
| [issue #2316](https://github.com/ROCm/MIOpen/issues/2316) | closed | discussion | Op2dTensorSquash doesn't fit into tensor operation paradigm and can't pass the tests. |
| [pull_request #2318](https://github.com/ROCm/MIOpen/pull/2318) | merged | patch not collected | Disable Op2dTensorLite kernel for the cases with wrong results |
| [pull_request #2319](https://github.com/ROCm/MIOpen/pull/2319) | closed | patch not collected | [driver] Fix prng seed by default |
| [pull_request #2325](https://github.com/ROCm/MIOpen/pull/2325) | merged | patch not collected | Fix ConvCkIgemmFwdV6r1DlopsNchw solver to reflect that its not dynamic |
| [pull_request #2328](https://github.com/ROCm/MIOpen/pull/2328) | merged | patch not collected | [HotFix] Fix build issue after #2286 |
| [issue #2332](https://github.com/ROCm/MIOpen/issues/2332) | closed | discussion | Post merge fixes for #2286: Simplify Invoker lambda |
| [pull_request #2335](https://github.com/ROCm/MIOpen/pull/2335) | merged | patch not collected | [HotFix][CI] fix HIP tidy issue from #2277 |
| [pull_request #2338](https://github.com/ROCm/MIOpen/pull/2338) | merged | patch not collected | Post Merg Fixes for 2305: Cache CK conv_ptr as a shared_ptr. Clean up by moving common code into functions |
| [issue #2341](https://github.com/ROCm/MIOpen/issues/2341) | closed | discussion | LRN NHWC calculation result error |
| [issue #2342](https://github.com/ROCm/MIOpen/issues/2342) | closed | discussion | RDNA3/7900XTX support |
| [issue #2344](https://github.com/ROCm/MIOpen/issues/2344) | closed | discussion | [pooling][average][FP16] PoolingBackwardNd: Correctness problems with big tensors |
| [pull_request #2346](https://github.com/ROCm/MIOpen/pull/2346) | merged | patch not collected | [bug fix]: add 2D constraint to Winograd solver |
| [pull_request #2350](https://github.com/ROCm/MIOpen/pull/2350) | merged | patch not collected | cmake: fix cmake/googletest.cmake on Windows |
| [pull_request #2354](https://github.com/ROCm/MIOpen/pull/2354) | merged | patch not collected | Fix parameter truncation for CK solvers |
| [pull_request #2357](https://github.com/ROCm/MIOpen/pull/2357) | merged | patch not collected | cmake: a few fixes for multi-config generators |
| [pull_request #2359](https://github.com/ROCm/MIOpen/pull/2359) | merged | patch not collected | fix sequences for Windows |
| [pull_request #2363](https://github.com/ROCm/MIOpen/pull/2363) | merged | patch not collected | half: fix compiling with HIP SDK 5.7+ on Windows |
| [pull_request #2364](https://github.com/ROCm/MIOpen/pull/2364) | merged | patch not collected | comgr: fix compiling with HIP SDK 5.5+ on Windows |
| [pull_request #2366](https://github.com/ROCm/MIOpen/pull/2366) | merged | patch not collected | fix dropout unit test on Windows |
| [pull_request #2367](https://github.com/ROCm/MIOpen/pull/2367) | merged | patch not collected | [HotFix] Fix issue with MIOPEN_THROW when expanded |
| [pull_request #2369](https://github.com/ROCm/MIOpen/pull/2369) | merged | patch not collected | Fix perf config search and serialization/deserialization |
| [pull_request #2370](https://github.com/ROCm/MIOpen/pull/2370) | merged | patch not collected | FIX:single element copy and  workspace size bugs |
| [pull_request #2372](https://github.com/ROCm/MIOpen/pull/2372) | merged | patch not collected | [pooling][backward][2D] Support wide pooling window. Fix FP16 correctness issues of Average pooling. |
| [pull_request #2376](https://github.com/ROCm/MIOpen/pull/2376) | merged | patch not collected | [HOTFIX] Restore safe implementation of MIOPEN_THROW |
| [pull_request #2387](https://github.com/ROCm/MIOpen/pull/2387) | merged | patch not collected | Patch fix for perf db after #2162 |
| [pull_request #2413](https://github.com/ROCm/MIOpen/pull/2413) | merged | patch not collected | Add typecast to config key |
| [pull_request #2414](https://github.com/ROCm/MIOpen/pull/2414) | merged | patch not collected | [Bug Fixes] miopen_rocblas_gemm_ex3 call - invoker cache extra elements - conv direct naive input cast |
| [pull_request #2425](https://github.com/ROCm/MIOpen/pull/2425) | merged | patch not collected | regression: do not use file system symbolic/hard links |
| [issue #2426](https://github.com/ROCm/MIOpen/issues/2426) | closed | discussion | Do not crash on malformed perf configs for CK kernels. |
| [pull_request #2435](https://github.com/ROCm/MIOpen/pull/2435) | merged | patch not collected | [Bug Fix] Compilation fix for -DMIOPEN_USE_ROCBLAS=Off |
| [pull_request #2436](https://github.com/ROCm/MIOpen/pull/2436) | merged | patch not collected | Fix weight tensor intialization to replace old PR1950 |
| [pull_request #2438](https://github.com/ROCm/MIOpen/pull/2438) | merged | patch not collected | remove ck solver's strides restriction |
| [issue #2440](https://github.com/ROCm/MIOpen/issues/2440) | closed | discussion | Post #2334 Merge Issue: Reference kernel for 3D convolution for non-packed tensors |
| [pull_request #2443](https://github.com/ROCm/MIOpen/pull/2443) | merged | patch not collected | [Bugfix] Add cast swapping for swapped gemm inputs. |
| [issue #2444](https://github.com/ROCm/MIOpen/issues/2444) | closed | discussion | Post merge fixes of PR 2394: Move IsPacked check to Solvers |
| [pull_request #2446](https://github.com/ROCm/MIOpen/pull/2446) | merged | patch not collected | [Bugfix] Kernel name fix, compilation err fix |
| [issue #2455](https://github.com/ROCm/MIOpen/issues/2455) | closed | discussion | [bug] cmake error at find_program(UNZIPPER lbunzip2 bunzip2) |
| [pull_request #2456](https://github.com/ROCm/MIOpen/pull/2456) | merged | patch not collected | [Doc] fix: update guides locations |
| [pull_request #2460](https://github.com/ROCm/MIOpen/pull/2460) | merged | patch not collected | Fix the return code on the workspace API |
| [pull_request #2464](https://github.com/ROCm/MIOpen/pull/2464) | merged | patch not collected | bg/fix_ck_guard_in_bn : fix CK guard around bn |
| [pull_request #2465](https://github.com/ROCm/MIOpen/pull/2465) | merged | patch not collected | [Bugfix] Layernorm Test: add missing hip_runtime.h include |
| [issue #2472](https://github.com/ROCm/MIOpen/issues/2472) | closed | discussion | [test] test_na_train error: 'MIO_BN_GFX110X' is not defined |
| [pull_request #2473](https://github.com/ROCm/MIOpen/pull/2473) | merged | patch not collected | [HotFix] Missing MIO_BN_GFX110X building kernels |
| [pull_request #2476](https://github.com/ROCm/MIOpen/pull/2476) | closed | patch not collected | [HOTFIX] fix fwd trans conv MakeFwdCtxAndProblem() intenal API |
| [pull_request #2477](https://github.com/ROCm/MIOpen/pull/2477) | closed | patch not collected | [HOTFIX] disable bwd_gemm solver to fix 2474 |
| [pull_request #2480](https://github.com/ROCm/MIOpen/pull/2480) | merged | patch not collected | Fix builds with rocBLAS that does not support F8 |
| [pull_request #2487](https://github.com/ROCm/MIOpen/pull/2487) | merged | patch not collected | Fix transposed convolutions |
| [issue #2500](https://github.com/ROCm/MIOpen/issues/2500) | closed | discussion | Find API picks the wrong workspace size from the DB.  |
| [issue #2505](https://github.com/ROCm/MIOpen/issues/2505) | closed | discussion | MIOpenDriver gemm is broken and MIOpenDriver gemmfp16 is disabled without a reason |
| [pull_request #2506](https://github.com/ROCm/MIOpen/pull/2506) | closed | patch not collected | Fix for end of line issue on Windows |
| [pull_request #2508](https://github.com/ROCm/MIOpen/pull/2508) | merged | patch not collected | Fix miopen package dependency roctracer etc |
| [pull_request #2515](https://github.com/ROCm/MIOpen/pull/2515) | merged | patch not collected | fix for end of line issue on Windows |
| [issue #2521](https://github.com/ROCm/MIOpen/issues/2521) | closed | discussion | [tests] Changing values of ENV variables may not work in GTests |
| [issue #2522](https://github.com/ROCm/MIOpen/issues/2522) | closed | discussion | [ConvOclDirectFwdGen][FP16] Memory access fault by GPU for certain configurations |
| [issue #2530](https://github.com/ROCm/MIOpen/issues/2530) | closed | discussion | [Tests] Test applicability issues with iGEMM MLIR |
| [issue #2539](https://github.com/ROCm/MIOpen/issues/2539) | closed | discussion | [Rework] Add checks on workspace params |
| [pull_request #2544](https://github.com/ROCm/MIOpen/pull/2544) | merged | patch not collected | [HOTFIX] Fix offline HIP builds after PR #2357. |
| [pull_request #2546](https://github.com/ROCm/MIOpen/pull/2546) | merged | patch not collected | ConvOclDirectFwdGen: Fixed out-of-bounds memory access |
| [pull_request #2549](https://github.com/ROCm/MIOpen/pull/2549) | merged | patch not collected | [Hotfix] when MLIR is not used in MIOpen |
| [pull_request #2551](https://github.com/ROCm/MIOpen/pull/2551) | merged | patch not collected | Remove incorrect comments in test/CmakeLists.txt |
| [pull_request #2552](https://github.com/ROCm/MIOpen/pull/2552) | merged | patch not collected | [quality] Fix: always define MIOPEN_LIBMLIR_SUPPORTS_GFX103X_DEFAULT |
| [pull_request #2557](https://github.com/ROCm/MIOpen/pull/2557) | closed | patch not collected | [test] fix gemm driver dataType initialization |
| [pull_request #2558](https://github.com/ROCm/MIOpen/pull/2558) | merged | patch not collected | [Test] fix gemm driver dataType initialization |
| [pull_request #2559](https://github.com/ROCm/MIOpen/pull/2559) | closed | patch not collected | fix compilation without CK on Windows |
| [pull_request #2560](https://github.com/ROCm/MIOpen/pull/2560) | merged | patch not collected | Bug fix for 3D Group Conv Backward data and weight update. Failure noticed when pads and strides are not 1 |
| [pull_request #2568](https://github.com/ROCm/MIOpen/pull/2568) | merged | patch not collected | fix compilation of math functions on Windows |
| [pull_request #2569](https://github.com/ROCm/MIOpen/pull/2569) | merged | patch not collected | fix printf type incompatibility between type specifiers |
| [pull_request #2573](https://github.com/ROCm/MIOpen/pull/2573) | closed | patch not collected | ROCm Node Fix  |
| [pull_request #2576](https://github.com/ROCm/MIOpen/pull/2576) | merged | patch not collected | [hot fix] disable the f8 test cases that failed the f8 reference kernel in gtest. |
| [pull_request #2577](https://github.com/ROCm/MIOpen/pull/2577) | merged | patch not collected | [hot fix] Disable f8 gtest cases that might cause CI fails. |
| [pull_request #2586](https://github.com/ROCm/MIOpen/pull/2586) | merged | patch not collected | Fix the f8 reference kernel issue that failed CI |
| [issue #2588](https://github.com/ROCm/MIOpen/issues/2588) | closed | discussion | [Fusion] Fusion plan is executed regardless of compiling results |
| [pull_request #2595](https://github.com/ROCm/MIOpen/pull/2595) | merged | patch not collected | Fix broken links in README.md |
| [issue #2596](https://github.com/ROCm/MIOpen/issues/2596) | closed | discussion | The content of README.md does not reside at rocm.docs.amd.com |
| [pull_request #2597](https://github.com/ROCm/MIOpen/pull/2597) | merged | patch not collected | Fix URLs (ROCmSoftwarePlatform -> ROCm) in the documentation and in comments in the source code. + more |
| [pull_request #2598](https://github.com/ROCm/MIOpen/pull/2598) | merged | patch not collected | Fix build with disabled CK (after #2523) |
| [pull_request #2601](https://github.com/ROCm/MIOpen/pull/2601) | merged | patch not collected | Fix broken links in CONTRIBUTING.md |
| [issue #2607](https://github.com/ROCm/MIOpen/issues/2607) | closed | discussion | [cmake] after #2574 set frugally-deep_FOUND to FALSE so package "frugally-deep" is considered to be NOT FOUND |
| [pull_request #2610](https://github.com/ROCm/MIOpen/pull/2610) | merged | patch not collected | fix find_package(... GLOBAL) for CMake < 3.24 |
| [pull_request #2613](https://github.com/ROCm/MIOpen/pull/2613) | merged | patch not collected | Get rid of legacy 2GiB offset limits in CallGemm*() and transpose*() internal APIs and kernels. |
| [pull_request #2615](https://github.com/ROCm/MIOpen/pull/2615) | closed | patch not collected | [hipRTC] Fix conflicting workaround with updated hipRTC |
| [issue #2617](https://github.com/ROCm/MIOpen/issues/2617) | closed | discussion | [ROCm 6.0][offline GPU compiler] DEV tests failing test_check_numerics_test test_reduce_test test_find_db |
| [pull_request #2619](https://github.com/ROCm/MIOpen/pull/2619) | merged | patch not collected | Proper fix for backward passes bwd/wrw for CK group conv 3d |
| [issue #2624](https://github.com/ROCm/MIOpen/issues/2624) | closed | discussion | [bug] asm igemm fwd kernel will have computation error when c <=4 and dilation_y > 1 |
| [pull_request #2629](https://github.com/ROCm/MIOpen/pull/2629) | merged | patch not collected | [HotFix] resolve unknown type issue after #2517 |
| [pull_request #2630](https://github.com/ROCm/MIOpen/pull/2630) | merged | patch not collected | [HOTFIX] Fix build with -DMIOPEN_USE_COMPOSABLEKERNEL=Off after #2517. |
| [issue #2633](https://github.com/ROCm/MIOpen/issues/2633) | closed | discussion | [Tests] Tests fail on gfx1030 for Fused solver for Fwd Convolution with Residual add, Bias add and then activation function (#2517) |
| [pull_request #2634](https://github.com/ROCm/MIOpen/pull/2634) | closed | patch not collected | [Tests] Fix fused CBRAA test on unsupported platforms after #2517 |
| [pull_request #2635](https://github.com/ROCm/MIOpen/pull/2635) | merged | patch not collected | [HOTFIX][tests] Limit applicability of ConvFwdBiasActivAPI/ConvFwdBiasResAddActivTest.ConvFusedAPI |
| [issue #2636](https://github.com/ROCm/MIOpen/issues/2636) | closed | discussion | #2599 silently removes some test executables and, consequently, the following tests from "Full test" stages: |
| [pull_request #2637](https://github.com/ROCm/MIOpen/pull/2637) | merged | patch not collected | [ROCm 6.1 RC] Fix build failures. [quality] Reorg standard includes in HIP sources. |
| [issue #2639](https://github.com/ROCm/MIOpen/issues/2639) | closed | discussion | IsApplicable should not throw exceptions instead of returning `false`. |
| [pull_request #2644](https://github.com/ROCm/MIOpen/pull/2644) | merged | patch not collected | [ROCm 6.0.1] Automatically activate the new HIPRTC PCH adaptations starting from the 6.0.24000 version. Fix some build errors. |
| [pull_request #2645](https://github.com/ROCm/MIOpen/pull/2645) | merged | patch not collected | Fix COMgr dependency in MIOpen package |
| [issue #2651](https://github.com/ROCm/MIOpen/issues/2651) | closed | discussion | [HIP Package] HIP version from cmake is unreliable  |
| [pull_request #2652](https://github.com/ROCm/MIOpen/pull/2652) | merged | patch not collected | [HOTFIX] Adapt to changes in HIP Mainline 417 (possibly future 6.1 RC) |
| [pull_request #2655](https://github.com/ROCm/MIOpen/pull/2655) | merged | patch not collected | clean up the setting of environment variables cross-platform |
| [pull_request #2657](https://github.com/ROCm/MIOpen/pull/2657) | merged | patch not collected | addkernels: fix operations on path for Windows |
| [pull_request #2658](https://github.com/ROCm/MIOpen/pull/2658) | merged | patch not collected | [ROCm 6.0.1] Fix merge error in #2652 that affects #2644. |
| [pull_request #2669](https://github.com/ROCm/MIOpen/pull/2669) | merged | patch not collected | [BF16][FP8][BF8] Fixed some specializations from `<limits>` and `<cmath>` |
| [pull_request #2677](https://github.com/ROCm/MIOpen/pull/2677) | merged | patch not collected | fix compilation on Windows |
| [pull_request #2681](https://github.com/ROCm/MIOpen/pull/2681) | closed | patch not collected | [DOC] Fix the naming template for the apt pre-compiled kernels packages. |
| [issue #2688](https://github.com/ROCm/MIOpen/issues/2688) | closed | discussion | Fix MIOpen Kernels Package naming |
| [pull_request #2690](https://github.com/ROCm/MIOpen/pull/2690) | merged | patch not collected | Fix compilation on SELS/RHEL after #2657 merged |
| [pull_request #2696](https://github.com/ROCm/MIOpen/pull/2696) | merged | patch not collected | [DOC] fix broken links in docs |
| [issue #2701](https://github.com/ROCm/MIOpen/issues/2701) | closed | discussion | [DB Install] Likely after #2347 `make install` does not install DB files correctly |
| [pull_request #2702](https://github.com/ROCm/MIOpen/pull/2702) | merged | patch not collected | [HotFix] Fix DB install after #2347 |
| [pull_request #2705](https://github.com/ROCm/MIOpen/pull/2705) | merged | patch not collected | [COMGR] Use OpenCL 2.0. [HIPRTC] Provide min/max limits for int. Fix build errors related to min/max limits for BF16. |
| [issue #2709](https://github.com/ROCm/MIOpen/issues/2709) | closed | discussion | [bug] `LFS_MISSING_FILES` not printed after #2347 |
| [pull_request #2710](https://github.com/ROCm/MIOpen/pull/2710) | merged | patch not collected | fix not reporting LFS missing files |
| [issue #2715](https://github.com/ROCm/MIOpen/issues/2715) | closed | discussion | Fix Google Test Single Executable Build Issue |
| [pull_request #2716](https://github.com/ROCm/MIOpen/pull/2716) | merged | patch not collected | [Solvers] Fix for #2663 ensure tensor dimensions are consumed by solvers correctly |
| [pull_request #2717](https://github.com/ROCm/MIOpen/pull/2717) | merged | patch not collected | Fix Gtest single executable build issue (#2715) |
| [pull_request #2719](https://github.com/ROCm/MIOpen/pull/2719) | merged | patch not collected | Do not use HIP runtime headers on Windows |
| [pull_request #2724](https://github.com/ROCm/MIOpen/pull/2724) | merged | patch not collected | [BugFix] Set System KDB journal_mode to Off |
| [pull_request #2725](https://github.com/ROCm/MIOpen/pull/2725) | merged | patch not collected | [HotFix] Fix namespace conflict issue in gtest after #2562 |
| [pull_request #2728](https://github.com/ROCm/MIOpen/pull/2728) | merged | patch not collected | [DB Install] fix for missing installation of *.fdb.txt and *.db files |
| [pull_request #2732](https://github.com/ROCm/MIOpen/pull/2732) | merged | patch not collected | fix build after #2657 and #2690 (boost::filesystem) |
| [issue #2735](https://github.com/ROCm/MIOpen/issues/2735) | closed | discussion | Batch transpose solver has tensor dim and stride limitations |
| [issue #2738](https://github.com/ROCm/MIOpen/issues/2738) | closed | discussion | [great confusion and developer time sink]: Convolution backward passes receive tensor pointers and descriptors in the wrong order |
| [pull_request #2741](https://github.com/ROCm/MIOpen/pull/2741) | merged | patch not collected | [6.0.x] Fix for issue #2734: Detect if "-fno-offload-uniform-block" works in HIP compiler. |
| [pull_request #2743](https://github.com/ROCm/MIOpen/pull/2743) | merged | patch not collected | Fix for issue #2734: Detect if "-fno-offload-uniform-block" works in HIP compiler. |
| [issue #2749](https://github.com/ROCm/MIOpen/issues/2749) | closed | discussion | [Gtests][standalone] Reset (unset) MIOPEN env vars (in TearDown) or enforce separate process for each test. |
| [issue #2756](https://github.com/ROCm/MIOpen/issues/2756) | closed | discussion | Incorrect default value for MIOpenDriver `--forw` option. |
| [pull_request #2761](https://github.com/ROCm/MIOpen/pull/2761) | merged | patch not collected | [hot fix] enable 2d grouped fwd convolution support on mi300 |
| [issue #2763](https://github.com/ROCm/MIOpen/issues/2763) | closed | discussion | Embedded builds are broken |
| [pull_request #2769](https://github.com/ROCm/MIOpen/pull/2769) | merged | patch not collected | Fixed incorrectly generated files |
| [pull_request #2770](https://github.com/ROCm/MIOpen/pull/2770) | merged | patch not collected | [HotFix] fix failed error bugs in conv backward weight solvers |
| [pull_request #2793](https://github.com/ROCm/MIOpen/pull/2793) | merged | patch not collected | Fixing linking issue for sqlite2txt on Windows |
| [issue #2799](https://github.com/ROCm/MIOpen/issues/2799) | closed | discussion | MLIR kernel perf regression after #2722 |
| [pull_request #2802](https://github.com/ROCm/MIOpen/pull/2802) | merged | patch not collected | [HotFix] Fix unpackdb after merging #2800 |
| [pull_request #2803](https://github.com/ROCm/MIOpen/pull/2803) | closed | patch not collected | [HotFix] fix unpackdb issue in cmakefile |
| [pull_request #2805](https://github.com/ROCm/MIOpen/pull/2805) | merged | patch not collected | Use std::vector<char> for binary blobs |
| [pull_request #2806](https://github.com/ROCm/MIOpen/pull/2806) | merged | patch not collected | Add client component with test package and fix single test binary not start |
| [pull_request #2810](https://github.com/ROCm/MIOpen/pull/2810) | merged | patch not collected | [Tests] Convert three regression tests to gTests |
| [pull_request #2820](https://github.com/ROCm/MIOpen/pull/2820) | merged | patch not collected | fix rocrand linking to MIOpenDriver on Windows |
| [pull_request #2822](https://github.com/ROCm/MIOpen/pull/2822) | merged | patch not collected | Add alignment to the workspace pointer passed to the reduction kernel |
| [issue #2828](https://github.com/ROCm/MIOpen/issues/2828) | closed | discussion | Reordering dimensions using miopenTransformTensor is broken |
| [pull_request #2837](https://github.com/ROCm/MIOpen/pull/2837) | merged | patch not collected | [Windows] fix handling environment variables |
| [pull_request #2838](https://github.com/ROCm/MIOpen/pull/2838) | merged | patch not collected | Fixes to support huge tensors. Enable huge tensors in ConvDirectNaive*. miopenSetTensorDescriptorV2 (BETA). |
| [pull_request #2857](https://github.com/ROCm/MIOpen/pull/2857) | merged | patch not collected | fix links |
| [issue #2860](https://github.com/ROCm/MIOpen/issues/2860) | closed | discussion | NHWC miopenOpTensor Add incorrect results |
| [issue #2867](https://github.com/ROCm/MIOpen/issues/2867) | closed | discussion | asm igemm wrw computation error with stride=2, padding=2, filter=3, h=w=1 |
| [pull_request #2875](https://github.com/ROCm/MIOpen/pull/2875) | merged | patch not collected | [MHA] Added forward numeric test. Fix some bugs in cpu and gpu implementations. Resolved some post-merge comments. |
| [issue #2881](https://github.com/ROCm/MIOpen/issues/2881) | closed | discussion | MIOPEN_USER_DB_PATH=. no longer works as it should after #2823 |
| [pull_request #2884](https://github.com/ROCm/MIOpen/pull/2884) | merged | patch not collected | Remove extra db path quotes introduced in #2823 |
| [pull_request #2896](https://github.com/ROCm/MIOpen/pull/2896) | merged | patch not collected | ConvProblemDescription: fix GetInSize(), GetOutSize() and GetWeightsSize() |
| [pull_request #2901](https://github.com/ROCm/MIOpen/pull/2901) | merged | patch not collected | [NFC] Fix leftover of #2251 (Remove src/kernels/MIOpenCheckNumerics.cl) |
| [pull_request #2905](https://github.com/ROCm/MIOpen/pull/2905) | merged | patch not collected | fix execution of a HIP compiler on Windows |
| [pull_request #2906](https://github.com/ROCm/MIOpen/pull/2906) | merged | patch not collected | fix lock file path creation on Windows |
| [pull_request #2934](https://github.com/ROCm/MIOpen/pull/2934) | merged | patch not collected | [HOTFIX] Fix typo introduced by #2894 and #2902 |
| [pull_request #2936](https://github.com/ROCm/MIOpen/pull/2936) | merged | patch not collected | [Workaround] Disable conv_hip_implicit_gemm_grouped_bwd_xdlops |
| [pull_request #2937](https://github.com/ROCm/MIOpen/pull/2937) | merged | patch not collected | [Doc] Fix extra space in doc link |
| [pull_request #2942](https://github.com/ROCm/MIOpen/pull/2942) | merged | patch not collected | [Doc] Fix extra space in doc link (#2937) |
| [pull_request #2943](https://github.com/ROCm/MIOpen/pull/2943) | merged | patch not collected | [Doc] Fix extra space in doc link (#2937) |
| [pull_request #2944](https://github.com/ROCm/MIOpen/pull/2944) | merged | patch not collected | Fix docs structure and broken link in Log & Debug and Argmax |
| [pull_request #2945](https://github.com/ROCm/MIOpen/pull/2945) | merged | patch not collected | [Doc] 6.1.0 - Fix docs structure and broken link in Log & Debug and Argmax (#… |
| [pull_request #2946](https://github.com/ROCm/MIOpen/pull/2946) | merged | patch not collected | [Doc] 6.1.1 - Fix docs structure and broken link in Log & Debug and Argmax (#… |
| [pull_request #2953](https://github.com/ROCm/MIOpen/pull/2953) | merged | patch not collected | [Windows] fix NOGPU backend compilation |
| [pull_request #2959](https://github.com/ROCm/MIOpen/pull/2959) | merged | patch not collected | Fix MIOpen throw message when MIOPEN_OFFLINE_COMPILER_PATHS_V2 is enabled |
| [pull_request #2963](https://github.com/ROCm/MIOpen/pull/2963) | merged | patch not collected | TunaNetv2.0 for MI300 with CK solvers fix |
| [pull_request #2965](https://github.com/ROCm/MIOpen/pull/2965) | merged | patch not collected | [Windows] graphapi: fix compilation due to conflicting definitions of std::min between MSVC and Clang |
| [issue #2967](https://github.com/ROCm/MIOpen/issues/2967) | closed | discussion | [GEMM group conv] Incorrect GPU time when GemmBwd1x1_stride1 and GemmFwd1x1_0_1 are invoked in "Run" mode. |
| [pull_request #2985](https://github.com/ROCm/MIOpen/pull/2985) | merged | patch not collected | fix ck instance |
| [pull_request #2986](https://github.com/ROCm/MIOpen/pull/2986) | merged | patch not collected | Fix excessive IsEnoughWorkspace warning messages after #2947 |
| [pull_request #2992](https://github.com/ROCm/MIOpen/pull/2992) | merged | patch not collected | Fix multiple softmax issues |
| [pull_request #3002](https://github.com/ROCm/MIOpen/pull/3002) | merged | patch not collected | [WORKAROUND] Disable the fix for #2851 implemented in #2891 |
| [pull_request #3003](https://github.com/ROCm/MIOpen/pull/3003) | merged | patch not collected | [MHA] turn on 'negative zero as nan' for FP8 numbers |
| [pull_request #3007](https://github.com/ROCm/MIOpen/pull/3007) | merged | patch not collected | [W/A] Link dl to MIOpen tests and fix GTest version in requirements |
| [pull_request #3010](https://github.com/ROCm/MIOpen/pull/3010) | merged | patch not collected | Follow up fixes for 2913 (Graph API find solution and execute plan) |
| [pull_request #3011](https://github.com/ROCm/MIOpen/pull/3011) | merged | patch not collected | [gTest] Fix environment variables not being set in CICD |
| [pull_request #3012](https://github.com/ROCm/MIOpen/pull/3012) | merged | patch not collected | Fix for Find 2.0 Mha test |
| [pull_request #3016](https://github.com/ROCm/MIOpen/pull/3016) | merged | patch not collected | fix embeded kernels on Windows |
| [issue #3023](https://github.com/ROCm/MIOpen/issues/3023) | closed | discussion | naive_conv_nonpacked_fwd_nchw_half_double_half in KDB cache breaks after #2863  |
| [pull_request #3033](https://github.com/ROCm/MIOpen/pull/3033) | merged | patch not collected | Fix memory leak when using deref() |
| [pull_request #3040](https://github.com/ROCm/MIOpen/pull/3040) | merged | patch not collected | Follow up fix for #3025 |
| [pull_request #3043](https://github.com/ROCm/MIOpen/pull/3043) | merged | patch not collected | fix compilation without rocblas |
| [pull_request #3052](https://github.com/ROCm/MIOpen/pull/3052) | merged | patch not collected | Fixes for FP8 Test for C Api Mha Forward |
| [pull_request #3053](https://github.com/ROCm/MIOpen/pull/3053) | merged | patch not collected | Bring back unordered_map to old systems and fix database embedding |
| [pull_request #3054](https://github.com/ROCm/MIOpen/pull/3054) | merged | patch not collected | [WA] Fix build issue on SLES RHEL8 by removing std::exclusive_scan |
| [pull_request #3055](https://github.com/ROCm/MIOpen/pull/3055) | merged | patch not collected | [HotFix] Fix environment variable build errors |
| [pull_request #3057](https://github.com/ROCm/MIOpen/pull/3057) | merged | patch not collected | [HotFix] fix the setworkspace issue for ck wrw solvers |
| [pull_request #3058](https://github.com/ROCm/MIOpen/pull/3058) | merged | patch not collected | fix network config issue in batch norm |
| [pull_request #3059](https://github.com/ROCm/MIOpen/pull/3059) | merged | patch not collected | fix wrw hip error |
| [pull_request #3061](https://github.com/ROCm/MIOpen/pull/3061) | merged | patch not collected | fix kdb issue caused by naive alpha and beta  support |
| [pull_request #3067](https://github.com/ROCm/MIOpen/pull/3067) | closed | patch not collected | [HotFix] Fix compilation on Windows after #3060 |
| [pull_request #3068](https://github.com/ROCm/MIOpen/pull/3068) | merged | patch not collected | Fix MIOpenDriver gemm with column ordering |
| [pull_request #3069](https://github.com/ROCm/MIOpen/pull/3069) | merged | patch not collected | Fix "Crunching the latest data, just for you. Hang tight…" |
| [pull_request #3070](https://github.com/ROCm/MIOpen/pull/3070) | merged | patch not collected | [HotFix] Fix compilation on Windows after #3060 |
| [pull_request #3081](https://github.com/ROCm/MIOpen/pull/3081) | closed | patch not collected | [Workaround] fix mem fault caused by GemmBwdRest solver by using 64bit index |
| [pull_request #3085](https://github.com/ROCm/MIOpen/pull/3085) | merged | patch not collected | [HotFix] Fix build errors on SLES due to incomplete C++17 support |
| [pull_request #3099](https://github.com/ROCm/MIOpen/pull/3099) | merged | patch not collected | Fix #3076 - issues related to in_offset overflow in Col2Im (2D and 3D) and Im2Col (2D only) |
| [pull_request #3111](https://github.com/ROCm/MIOpen/pull/3111) | merged | patch not collected | [debugging] Make naive conv solvers obey MIOPEN_DEBUG_HIP_KERNELS |
| [pull_request #3114](https://github.com/ROCm/MIOpen/pull/3114) | merged | patch not collected | [Fixes CI] Fixed tidy hang |
| [issue #3115](https://github.com/ROCm/MIOpen/issues/3115) | closed | discussion | [External CI][hipBLASLt] Build Issue with missing header file 'hipblas-common/hipblas-common.h' file not found |
| [pull_request #3117](https://github.com/ROCm/MIOpen/pull/3117) | merged | patch not collected | [WA] Remove exception checking tests for unsupported hardware |
| [pull_request #3123](https://github.com/ROCm/MIOpen/pull/3123) | merged | patch not collected | [bug][tests] Fix broken tests |
| [pull_request #3126](https://github.com/ROCm/MIOpen/pull/3126) | merged | patch not collected | Fix GCC8 linking issues with stdc++fs |
| [pull_request #3127](https://github.com/ROCm/MIOpen/pull/3127) | merged | patch not collected | fix bnorm args log info |
| [issue #3129](https://github.com/ROCm/MIOpen/issues/3129) | closed | discussion | getters for conv::ProblemDescription return incorrect values |
| [pull_request #3131](https://github.com/ROCm/MIOpen/pull/3131) | merged | patch not collected | Fixed redundant find on failed fusion fallback |
| [pull_request #3150](https://github.com/ROCm/MIOpen/pull/3150) | merged | patch not collected | [gtest] Fix log test error |
| [issue #3174](https://github.com/ROCm/MIOpen/issues/3174) | closed | discussion | [tests] Remove default datatype and fail when datatype is not set. Fix tests. |
| [pull_request #3177](https://github.com/ROCm/MIOpen/pull/3177) | merged | patch not collected | Deduplicated ValidateGroupCount and fixed incorrect usage |
| [pull_request #3179](https://github.com/ROCm/MIOpen/pull/3179) | merged | patch not collected | windows fix, build without GEMM |
| [pull_request #3184](https://github.com/ROCm/MIOpen/pull/3184) | merged | patch not collected | [Fix][TransformTensor] Ignore output buffer when BETA=0 |
| [pull_request #3190](https://github.com/ROCm/MIOpen/pull/3190) | closed | patch not collected | [DRAFT] Fix op tensor nhwc |
| [pull_request #3194](https://github.com/ROCm/MIOpen/pull/3194) | merged | patch not collected | Revert "[Fix][TransformTensor] Ignore output buffer when BETA=0 (#3184)" |
| [pull_request #3195](https://github.com/ROCm/MIOpen/pull/3195) | merged | patch not collected | Update CK commit hash to include fix for gfx12 |
| [pull_request #3196](https://github.com/ROCm/MIOpen/pull/3196) | merged | patch not collected | Replace sync hipMemset with async hipMemset |
| [pull_request #3203](https://github.com/ROCm/MIOpen/pull/3203) | merged | patch not collected | fix bn layout network config caching issue |
| [pull_request #3220](https://github.com/ROCm/MIOpen/pull/3220) | merged | patch not collected | [gTests]Fix GTEST_SKIP kills all gtests in miopen_gtest |
| [pull_request #3231](https://github.com/ROCm/MIOpen/pull/3231) | merged | patch not collected | Fix implementation with average and update reference links |
| [pull_request #3232](https://github.com/ROCm/MIOpen/pull/3232) | merged | patch not collected | Fix to prevent recording events when handle doesnt have profiling enabled |
| [pull_request #3239](https://github.com/ROCm/MIOpen/pull/3239) | merged | patch not collected | Fix ConvBiasResAddActivation_fwd tests failing on Navi |
| [pull_request #3243](https://github.com/ROCm/MIOpen/pull/3243) | merged | patch not collected | Fix stream not being set when calling hipMemsetAsync |
| [pull_request #3244](https://github.com/ROCm/MIOpen/pull/3244) | merged | patch not collected | Fix stream not being set when calling hipMemsetAsync |
| [pull_request #3245](https://github.com/ROCm/MIOpen/pull/3245) | merged | patch not collected | Fix gfx908 timing out during pipeline stages |
| [pull_request #3248](https://github.com/ROCm/MIOpen/pull/3248) | merged | patch not collected | [Bug] Get kernel after the stream change |
| [pull_request #3249](https://github.com/ROCm/MIOpen/pull/3249) | merged | patch not collected | [Bug] missing split_k from end of kernel_id in ck wrw |
| [pull_request #3250](https://github.com/ROCm/MIOpen/pull/3250) | merged | patch not collected | fix issue with extra indented code block in generated docs |
| [pull_request #3258](https://github.com/ROCm/MIOpen/pull/3258) | merged | patch not collected | Update CK commit to include legacy OS fix |
| [pull_request #3263](https://github.com/ROCm/MIOpen/pull/3263) | merged | patch not collected | fix compilation with HIP SDK 6.2 on Windows |
| [pull_request #3266](https://github.com/ROCm/MIOpen/pull/3266) | merged | patch not collected | Fix compilation HIPNOGPU when HIPBLASLT is OFF |
| [pull_request #3272](https://github.com/ROCm/MIOpen/pull/3272) | merged | patch not collected | Timing accuracy for EvaluteInvokers |
| [pull_request #3273](https://github.com/ROCm/MIOpen/pull/3273) | merged | patch not collected | Increase test accuracy for generic search. |
| [issue #3279](https://github.com/ROCm/MIOpen/issues/3279) | closed | discussion | [gfx110x] ConvDirectNaiveConvFwd mistakenly not applicable after #3213 |
| [pull_request #3283](https://github.com/ROCm/MIOpen/pull/3283) | merged | patch not collected | Fix driver being leaked in MIOpenDriver |
| [pull_request #3284](https://github.com/ROCm/MIOpen/pull/3284) | merged | patch not collected | [BugFix] Fix ConvDirectNaiveConvFwd not applicable after #3213 |
| [pull_request #3285](https://github.com/ROCm/MIOpen/pull/3285) | merged | patch not collected | Fixed incorrect transpose in find 2.0 |
| [pull_request #3291](https://github.com/ROCm/MIOpen/pull/3291) | merged | patch not collected | Fix ReadonlyRamDb memory leak |
| [pull_request #3299](https://github.com/ROCm/MIOpen/pull/3299) | merged | patch not collected | [BUG] fix for memcopy data race |
| [pull_request #3316](https://github.com/ROCm/MIOpen/pull/3316) | merged | patch not collected | Updating CK commit and fix dockerfile out of sync issue |
| [pull_request #3333](https://github.com/ROCm/MIOpen/pull/3333) | closed | patch not collected | [HotFix] fix MHA build |
| [pull_request #3334](https://github.com/ROCm/MIOpen/pull/3334) | merged | patch not collected | [GTEST]Fix miopen_gtest missing from package |
| [pull_request #3344](https://github.com/ROCm/MIOpen/pull/3344) | merged | patch not collected | fix BN CK kernel id name |
| [pull_request #3347](https://github.com/ROCm/MIOpen/pull/3347) | merged | patch not collected | fix driver for old ocl kernel |
| [pull_request #3353](https://github.com/ROCm/MIOpen/pull/3353) | merged | patch not collected | Fix to include workspace for bf16 WRW conv |
| [pull_request #3355](https://github.com/ROCm/MIOpen/pull/3355) | merged | patch not collected | Bg/fix bn solvers is applicable |
| [pull_request #3356](https://github.com/ROCm/MIOpen/pull/3356) | merged | patch not collected | Fix formatting |
| [pull_request #3357](https://github.com/ROCm/MIOpen/pull/3357) | merged | patch not collected | fix test issue, was testing nhwc for OCL |
| [pull_request #3358](https://github.com/ROCm/MIOpen/pull/3358) | merged | patch not collected | fix OCL kernel bracket MIOpenBatchNormActivFwdTrainSpatial.cl |
| [pull_request #3359](https://github.com/ROCm/MIOpen/pull/3359) | merged | patch not collected | fix negative cache results |
| [pull_request #3360](https://github.com/ROCm/MIOpen/pull/3360) | merged | patch not collected | Fix double accumulation |
| [issue #3366](https://github.com/ROCm/MIOpen/issues/3366) | closed | discussion | Fix post-merge comments in #3351 |
| [pull_request #3368](https://github.com/ROCm/MIOpen/pull/3368) | merged | patch not collected | fix batch norm driver command for some configs that were failing |
| [pull_request #3371](https://github.com/ROCm/MIOpen/pull/3371) | merged | patch not collected | [GTEST]Fix miopen_gtest missing from package (#3334) |
| [pull_request #3372](https://github.com/ROCm/MIOpen/pull/3372) | merged | patch not collected | fix bn 3d issue |
| [pull_request #3374](https://github.com/ROCm/MIOpen/pull/3374) | merged | patch not collected | Cherry pick of solver fixes for 6.3 release |
| [pull_request #3377](https://github.com/ROCm/MIOpen/pull/3377) | merged | patch not collected | Bharriso/fix ck conv backward data |
| [pull_request #3378](https://github.com/ROCm/MIOpen/pull/3378) | merged | patch not collected | Fix the fwd convolution Nan output issue  |
| [pull_request #3381](https://github.com/ROCm/MIOpen/pull/3381) | merged | patch not collected | Fix #2688 (Rename miopenkernels-* to miopen-hip-*) |
| [issue #3384](https://github.com/ROCm/MIOpen/issues/3384) | closed | discussion | Error checking for solutions retrieved from Perf db |
| [pull_request #3388](https://github.com/ROCm/MIOpen/pull/3388) | closed | patch not collected | Revert "Fixed incorrect transpose in find 2.0" |
| [pull_request #3390](https://github.com/ROCm/MIOpen/pull/3390) | merged | patch not collected | Staging fixes for BN and find2.0 issues |
| [pull_request #3403](https://github.com/ROCm/MIOpen/pull/3403) | merged | patch not collected | Fix Nan issue in convolution asm Kernel with NCHW layout |
| [pull_request #3407](https://github.com/ROCm/MIOpen/pull/3407) | merged | patch not collected | [Bug] Fix issue with WRW heuristics instance selection |
| [issue #3408](https://github.com/ROCm/MIOpen/issues/3408) | closed | discussion | Implement `InlineVector` and use it for lens and strides in TensorDescriptor |
| [pull_request #3411](https://github.com/ROCm/MIOpen/pull/3411) | merged | patch not collected | Fix kernel time not accumulating properly for gemm wrw |
| [pull_request #3416](https://github.com/ROCm/MIOpen/pull/3416) | merged | patch not collected | Move tensor_set/scale/cast/copy to gtest |
| [pull_request #3418](https://github.com/ROCm/MIOpen/pull/3418) | merged | patch not collected | Fix transpose conv issues |
| [pull_request #3420](https://github.com/ROCm/MIOpen/pull/3420) | merged | patch not collected | [Bug] Fix issue with WRW heuristics instance selection (#3407) |
| [pull_request #3421](https://github.com/ROCm/MIOpen/pull/3421) | merged | patch not collected | Fix Nan issue in convolution asm Kernel with NCHW layout (#3403) |
| [pull_request #3423](https://github.com/ROCm/MIOpen/pull/3423) | merged | patch not collected | Fix hip-tidy build |
| [pull_request #3428](https://github.com/ROCm/MIOpen/pull/3428) | merged | patch not collected | [BUG] Fix memory leak in GraphExecutorFind20 |
| [pull_request #3434](https://github.com/ROCm/MIOpen/pull/3434) | closed | patch not collected | [CONV] fix naive conv kernel for large tensors |
| [pull_request #3435](https://github.com/ROCm/MIOpen/pull/3435) | merged | patch not collected | [HotFix] Fix Fin interface |
| [pull_request #3437](https://github.com/ROCm/MIOpen/pull/3437) | merged | patch not collected | Fix kernel cache threading |
| [pull_request #3440](https://github.com/ROCm/MIOpen/pull/3440) | closed | patch not collected | Fix incorrect casting of ASM solvers when using bf16 datatype |
| [pull_request #3443](https://github.com/ROCm/MIOpen/pull/3443) | merged | patch not collected | Fix tensor casting happening in all cases |
| [pull_request #3448](https://github.com/ROCm/MIOpen/pull/3448) | merged | patch not collected | Fix missing isnan definition on libstdc++ >=14 systems |
| [pull_request #3453](https://github.com/ROCm/MIOpen/pull/3453) | merged | patch not collected | Update rocm-recipes for boost link |
| [pull_request #3455](https://github.com/ROCm/MIOpen/pull/3455) | merged | patch not collected | Fix tensor casting happening in all cases (#3443) |
| [pull_request #3456](https://github.com/ROCm/MIOpen/pull/3456) | merged | patch not collected | Update rocm-recipes for boost link (#3453) |
| [pull_request #3457](https://github.com/ROCm/MIOpen/pull/3457) | merged | patch not collected | Update rocm-recipes for boost link (#3453) |
| [pull_request #3460](https://github.com/ROCm/MIOpen/pull/3460) | merged | patch not collected | Fix tuning timing results |
| [pull_request #3461](https://github.com/ROCm/MIOpen/pull/3461) | merged | patch not collected | Fix tensor casting happening in all cases for BF16 & FP16 WRW |
| [pull_request #3467](https://github.com/ROCm/MIOpen/pull/3467) | merged | patch not collected | Fix build issue with libc++ |
| [pull_request #3472](https://github.com/ROCm/MIOpen/pull/3472) | merged | patch not collected | [Bug] Fix tensor casting happening for BF16 BWDs when not using a split-k kernel |
| [pull_request #3487](https://github.com/ROCm/MIOpen/pull/3487) | merged | patch not collected | Use state for disabling deterministic instead of environment variable |
| [pull_request #3489](https://github.com/ROCm/MIOpen/pull/3489) | merged | patch not collected | Fix building with `-DMIOPEN_ENABLE_SQLITE_KERN_CACHE=OFF` |
| [pull_request #3490](https://github.com/ROCm/MIOpen/pull/3490) | merged | patch not collected | [HOTFIX] Fix .altmacro compile issues |
| [issue #3491](https://github.com/ROCm/MIOpen/issues/3491) | closed | discussion | [Bug?] BackendEngineDescriptor is not marked as finalized when it is created from Engine. |
| [pull_request #3503](https://github.com/ROCm/MIOpen/pull/3503) | merged | patch not collected | Fix for CPU_kernel_inliner_NONE run (partial fix for SWDEV-503936) |
| [pull_request #3504](https://github.com/ROCm/MIOpen/pull/3504) | merged | patch not collected | [RNN][gtest] GRU test fix |
| [pull_request #3507](https://github.com/ROCm/MIOpen/pull/3507) | merged | patch not collected | Set mFinalized to true in BackendEngineDescriptor contructor |
| [pull_request #3508](https://github.com/ROCm/MIOpen/pull/3508) | merged | patch not collected | Fix package stage not running properly |
| [pull_request #3514](https://github.com/ROCm/MIOpen/pull/3514) | merged | patch not collected | [HotFix] Fix Windows build after #3494 |
| [pull_request #3533](https://github.com/ROCm/MIOpen/pull/3533) | merged | patch not collected | fix misa perms |
| [pull_request #3557](https://github.com/ROCm/MIOpen/pull/3557) | merged | patch not collected | Fix docker build |
| [pull_request #3560](https://github.com/ROCm/MIOpen/pull/3560) | merged | patch not collected | Revert CK hash changes and docker fixes |
| [pull_request #3561](https://github.com/ROCm/MIOpen/pull/3561) | merged | patch not collected | clang fix |
| [pull_request #3579](https://github.com/ROCm/MIOpen/pull/3579) | merged | patch not collected | Fix flop count for conv3d |
| [pull_request #3581](https://github.com/ROCm/MIOpen/pull/3581) | merged | patch not collected | Fix SWDEV-518994 |
| [pull_request #3583](https://github.com/ROCm/MIOpen/pull/3583) | merged | patch not collected | fix bn tuning issue with CK batchnorm solvers |
| [pull_request #3626](https://github.com/ROCm/MIOpen/pull/3626) | merged | patch not collected | Fix winograd tolerance for MI100 |
| [pull_request #3628](https://github.com/ROCm/MIOpen/pull/3628) | merged | patch not collected | Fix hipRTC compilation issue for float8 |
| [pull_request #3637](https://github.com/ROCm/MIOpen/pull/3637) | merged | patch not collected | [tests] Fix tolerance for miopenConvolutionAlgoImplicitGEMM on MI100 |
| [pull_request #3651](https://github.com/ROCm/MIOpen/pull/3651) | merged | patch not collected | [TESTS] Fix KTN test failures |
| [pull_request #3654](https://github.com/ROCm/MIOpen/pull/3654) | merged | patch not collected | [GTests] Fix for SWDEV-522871 |
| [pull_request #3657](https://github.com/ROCm/MIOpen/pull/3657) | closed | patch not collected | Release fixes/fix nhwc support |
| [pull_request #3666](https://github.com/ROCm/MIOpen/pull/3666) | merged | patch not collected | Add out-of-bounds memory checking for GPUMem buffers and sub-buffers |
| [pull_request #3670](https://github.com/ROCm/MIOpen/pull/3670) | merged | patch not collected | [FIX] replacement for deprecated intrinsics. |
| [pull_request #3674](https://github.com/ROCm/MIOpen/pull/3674) | merged | patch not collected | Docs: Fix a few errors in the Table of Contents |
| [pull_request #3675](https://github.com/ROCm/MIOpen/pull/3675) | merged | patch not collected | Cherry-pick to rocm-rel-6.4: Docs: Fix a few errors in the Table of Contents (#3674) |
| [pull_request #3676](https://github.com/ROCm/MIOpen/pull/3676) | merged | patch not collected | Cherry-pick to docs/6.4.0: Docs Fix a few errors in the Table of Contents (#3674) |
| [pull_request #3678](https://github.com/ROCm/MIOpen/pull/3678) | merged | patch not collected | [tests] Fix SWDEV-527347 |
| [pull_request #3687](https://github.com/ROCm/MIOpen/pull/3687) | closed | patch not collected | [solvers] Fix ConvWinoFury for gfx1151 |
| [pull_request #3688](https://github.com/ROCm/MIOpen/pull/3688) | merged | patch not collected | BN: Fix heuristics bwd and fwd |
| [pull_request #3689](https://github.com/ROCm/MIOpen/pull/3689) | merged | patch not collected | [FIX] HipImplicitGemm add atomics intrinsic |
| [pull_request #3697](https://github.com/ROCm/MIOpen/pull/3697) | merged | patch not collected | [Hotfix]delete the buggy mha f8 code section |
| [pull_request #3706](https://github.com/ROCm/MIOpen/pull/3706) | merged | patch not collected | [HOTFIX] Fix .altmacro compile issues |
| [pull_request #3707](https://github.com/ROCm/MIOpen/pull/3707) | merged | patch not collected | Rjs/fix ck gfx uppercase |
| [pull_request #3713](https://github.com/ROCm/MIOpen/pull/3713) | merged | patch not collected | Fix issues code change has with clang-tidy on PR #3709 |
| [pull_request #3715](https://github.com/ROCm/MIOpen/pull/3715) | merged | patch not collected | Skip FindCore when user specified workspace is smaller than required |
| [pull_request #3716](https://github.com/ROCm/MIOpen/pull/3716) | merged | patch not collected | [BUG][TESTS] Add unit tests for conv asm 1x1u bwdwrw3x3 3x3u 1x1uv2 |
| [pull_request #3718](https://github.com/ROCm/MIOpen/pull/3718) | merged | patch not collected | Changes needed to fix build issues with latest environment change |
| [pull_request #3724](https://github.com/ROCm/MIOpen/pull/3724) | merged | patch not collected | Fix static tests failing due to missing rocBLAS linkage when MIOpen is built as a static lib |
| [issue #3726](https://github.com/ROCm/MIOpen/issues/3726) | closed | discussion | RuntimeError: miopenStatusUnknownError  convolutionocl.cpp:790: Forward Convolution cannot be executed due to incorrect params |
| [pull_request #3727](https://github.com/ROCm/MIOpen/pull/3727) | merged | patch not collected | BN: fix bug from sanitizer |
| [pull_request #3728](https://github.com/ROCm/MIOpen/pull/3728) | merged | patch not collected | Compilation fixes for the case MIOPEN_USE_ROCBLAS=OFF |
| [issue #3735](https://github.com/ROCm/MIOpen/issues/3735) | closed | discussion | conv_wino_fury_RxS for gfx1151 crashes |
| [pull_request #3740](https://github.com/ROCm/MIOpen/pull/3740) | merged | patch not collected | Bnorm fused fix bwd |
| [pull_request #3741](https://github.com/ROCm/MIOpen/pull/3741) | merged | patch not collected | Update the applicability checks to take into account all descriptors |
| [pull_request #3744](https://github.com/ROCm/MIOpen/pull/3744) | merged | patch not collected | [HOTFIX] Fix Winograd Rage group convolution |
| [pull_request #3745](https://github.com/ROCm/MIOpen/pull/3745) | merged | patch not collected | Fix variable name issue in activation |
| [pull_request #3754](https://github.com/ROCm/MIOpen/pull/3754) | closed | patch not collected | Disable offload compress for testing env |
| [issue #3770](https://github.com/ROCm/MIOpen/issues/3770) | closed | discussion | Fix false negatives from gtests that use test/driver.hpp |
| [pull_request #3774](https://github.com/ROCm/MIOpen/pull/3774) | merged | patch not collected | Sg/fix compiler 6.5.0 issues |
| [pull_request #3778](https://github.com/ROCm/MIOpen/pull/3778) | merged | patch not collected | Fix the nightly build on jenkins. |
| [pull_request #3786](https://github.com/ROCm/MIOpen/pull/3786) | merged | patch not collected | [BUG] [CONV] Fix incorrect stride calculation when w=1/h=1 in MISA solvers |
| [pull_request #3799](https://github.com/ROCm/MIOpen/pull/3799) | closed | patch not collected | [Draft] of some fixes for the 7.0 hipRTC changes |
| [pull_request #3800](https://github.com/ROCm/MIOpen/pull/3800) | closed | patch not collected | Draft of fixes for the 7.0 hipRTC changes |
| [pull_request #3801](https://github.com/ROCm/MIOpen/pull/3801) | closed | patch not collected | DRAFT of fixing reduce testing issues |
| [pull_request #3803](https://github.com/ROCm/MIOpen/pull/3803) | merged | patch not collected | All 7.0 hipRTC fixes |
| [pull_request #3809](https://github.com/ROCm/MIOpen/pull/3809) | merged | patch not collected | Fix NOCK build break  |
| [pull_request #3815](https://github.com/ROCm/MIOpen/pull/3815) | merged | patch not collected | fix no ck compilation fail |
| [pull_request #3818](https://github.com/ROCm/MIOpen/pull/3818) | merged | patch not collected | Fix Segfault on WRW Backwards |
| [pull_request #3827](https://github.com/ROCm/MIOpen/pull/3827) | merged | patch not collected | [GCBA] fix to fp16 and fp32 |
| [pull_request #3833](https://github.com/ROCm/MIOpen/pull/3833) | merged | patch not collected | Fix NCHW precision issues for fused CBA/CA solvers |
| [pull_request #3836](https://github.com/ROCm/MIOpen/pull/3836) | merged | patch not collected | Revert "[BUG] [CONV] Fix incorrect stride calculation when w=1/h=1 in… |
| [pull_request #3838](https://github.com/ROCm/MIOpen/pull/3838) | merged | patch not collected | Resolve issue with gfx90a transpose |
| [pull_request #3842](https://github.com/ROCm/MIOpen/pull/3842) | merged | patch not collected | Fixing a name typo in Im2d2ColGPU() |
| [pull_request #3844](https://github.com/ROCm/MIOpen/pull/3844) | closed | patch not collected | Fix CK Inline build to pull include directories correctly |
| [pull_request #3845](https://github.com/ROCm/MIOpen/pull/3845) | merged | patch not collected | Fix CBA driver random number generation and type casting |
| [pull_request #3846](https://github.com/ROCm/MIOpen/pull/3846) | merged | patch not collected | Fix layout calculation logic to match for Enum & String |
| [pull_request #3847](https://github.com/ROCm/MIOpen/pull/3847) | merged | patch not collected | [HOTFIX] Fix Wino Rage applicability |
| [pull_request #3848](https://github.com/ROCm/MIOpen/pull/3848) | merged | patch not collected | Revert "Fixing a name typo in Im2d2ColGPU()" |
| [pull_request #3849](https://github.com/ROCm/MIOpen/pull/3849) | merged | patch not collected | Fix BF16 intrinsic names |
| [pull_request #3850](https://github.com/ROCm/MIOpen/pull/3850) | merged | patch not collected | [GTESTS] Fix violation of gtest formatting checks after #3829 |
| [pull_request #3852](https://github.com/ROCm/MIOpen/pull/3852) | merged | patch not collected | Fix no ck build |
| [pull_request #3853](https://github.com/ROCm/MIOpen/pull/3853) | closed | patch not collected | Rjs/AD/fix inline build |
| [pull_request #3854](https://github.com/ROCm/MIOpen/pull/3854) | merged | patch not collected | [DRIVER] Fix inconsistent and incorrect conv stats prints |
| [pull_request #3855](https://github.com/ROCm/MIOpen/pull/3855) | merged | patch not collected | support nhwc and fix workspace |
| [pull_request #3856](https://github.com/ROCm/MIOpen/pull/3856) | merged | patch not collected | Revert clearing hotfix, and point at CK clearing fix hash |
| [pull_request #3858](https://github.com/ROCm/MIOpen/pull/3858) | merged | patch not collected | Revert layout changes  |
| [pull_request #3859](https://github.com/ROCm/MIOpen/pull/3859) | closed | patch not collected | Prefer using restrictive layout calcs and only fallback to less restrictive |
| [pull_request #3867](https://github.com/ROCm/MIOpen/pull/3867) | merged | patch not collected | [BUG] [CONV] Fix incorrect stride calculation in MISA solvers |
| [pull_request #3874](https://github.com/ROCm/MIOpen/pull/3874) | merged | patch not collected | Fixing a name typo in Im2d2ColGPU() and update network config |
| [pull_request #3876](https://github.com/ROCm/MIOpen/pull/3876) | merged | patch not collected | Fix the workspace calculation in miopenConvolutionABBackwardWeightsGetWorkSpaceSize |
| [pull_request #3880](https://github.com/ROCm/MIOpen/pull/3880) | merged | patch not collected | Fix or remove Intersphinx links on API reference page |
| [pull_request #3883](https://github.com/ROCm/MIOpen/pull/3883) | merged | patch not collected | Release fixes/synchup to staging |
| [pull_request #3889](https://github.com/ROCm/MIOpen/pull/3889) | closed | patch not collected | Fix slow bn test skip |
| [pull_request #3895](https://github.com/ROCm/MIOpen/pull/3895) | merged | patch not collected | Fix performance drop on gfx950 due to transpose kernel use |
| [pull_request #3897](https://github.com/ROCm/MIOpen/pull/3897) | merged | patch not collected | Cherry-pick to release/rocm-rel-70: Fix or remove Intersphinx links on API reference page (#3880) |
| [pull_request #3900](https://github.com/ROCm/MIOpen/pull/3900) | closed | patch not collected | Fix numerical issue in batch norm caused by accumulating fp errors |
| [pull_request #3902](https://github.com/ROCm/MIOpen/pull/3902) | merged | patch not collected | Cherry-pick to docs/6.4.2: Fix or remove Intersphinx links on API reference page (#3880) |
| [pull_request #3911](https://github.com/ROCm/MIOpen/pull/3911) | closed | patch not collected | MIOpen release fixes for 7.0 RC2 |
| [pull_request #3914](https://github.com/ROCm/MIOpen/pull/3914) | merged | patch not collected | Fix error and silent failure in Git hooks install script |
| [pull_request #3924](https://github.com/ROCm/MIOpen/pull/3924) | merged | patch not collected | Fix or remove Intersphinx links on API reference page (#3880) |
| [pull_request #3951](https://github.com/ROCm/MIOpen/pull/3951) | closed | patch not collected | Users/jeonghyun/asan ck kernels hang mi open unit tests |
| [pull_request #3958](https://github.com/ROCm/MIOpen/pull/3958) | closed | patch not collected | Fix uint32 gridDim overflow in naive conv on large batch  |
| [issue #3965](https://github.com/ROCm/MIOpen/issues/3965) | open | discussion | [ASAN][gfx950] CTCLossGPU heap-buffer-overflow in Smoke/GPU_CTC_FP32 |
