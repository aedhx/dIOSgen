# Écarts connus avec les tests d'origine du moteur

Tests d'ios-homescreen (commit `9764954`) lancés sur le moteur corrigé, le 16 décembre 2026 :
456 réussis, 5 échecs. Les tests des correctifs : 65 réussis.

| Test en échec | Correctif | Raison |
|---|---|---|
| `tests/test_api.py::test_a_whole_session_through_the_api` | `widget-ids` | Un widget configuré est écrit avec un `uniqueIdentifier` en plus |
| `tests/test_cli.py::test_layout_files_keep_widget_data_through_a_round_trip` | `widget-ids` | Idem |
| `tests/test_planner.py::test_round_trip_keeps_widgets_web_clips_and_web_apps_byte_for_byte` | `widget-ids` | Idem |
| `tests/test_workflow.py::test_full_home_screen_export_plan_apply_read_is_identical` | `widget-ids` | Idem |
| `tests/test_ui_server.py::test_unchanged_layout_is_not_dirty` | `written-pins` | La réponse de `/api/plan` contient un champ `approval` en plus |

Vérification : avec tous les correctifs sauf `widget-ids`, il ne reste que le dernier échec.

À noter pour le plan 2 : `/api/plan` renvoie `approval`, à repasser à `/api/apply` dans `expect_plan`.
